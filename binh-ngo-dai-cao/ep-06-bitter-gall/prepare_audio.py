"""Chuẩn bị mốc giọng do người dùng tự thu, không gọi API ElevenLabs.

  python prepare_audio.py --hook H.mp3 --binh B.mp3 --chot C.mp3 --model /path/to/whisper-small
  python prepare_audio.py --tho T.mp3 --model /path/to/whisper-small

Dữ liệu chuẩn là kich-ban.md. Mốc do ASR ước lượng, không phải forced alignment của ElevenLabs.
MP3/WAV giọng không đưa vào Git. Chạy trong thư mục tập. Có thể tái dùng kết quả ASR
{segments: [{words: [{word,start,end},...]}]} hoặc list segment bằng --asr-dir.
"""
import argparse, difflib, json, re, subprocess, unicodedata, wave
from pathlib import Path
import numpy as np
SR=48000
AUDIO=Path("audio")

# File chốt thu kèm câu móc cũ. Phim không dùng nữa (tl.py cắt ở CHOT_HET), nhưng vẫn cần để căn chữ.
MOC_CU="Trong bài cáo ấy, Nguyễn Trãi còn dùng hai chữ, để gọi thẳng hoàng đế nhà Minh. Đó là hai chữ gì?"

def script():
    sec={}
    for section in re.split(r"^### ",Path("kich-ban.md").read_text().split("## Bảng cảnh")[0],flags=re.M)[1:]:
        lines=section.splitlines()
        sec[lines[0].split()[0]]=" ".join(x[2:] for x in lines[1:] if x.startswith("> "))
    return sec

def decode(path,sr=SR):
    return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(path),"-f","f32le","-ac","1","-ar",str(sr),"-"],check=True,capture_output=True).stdout,np.float32)

def save_wave(path, samples):
    with wave.open(str(path),"wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((samples.clip(-1,1)*32767).astype("<i2").tobytes())

def bare(s):
    return re.sub(r"\W","",unicodedata.normalize("NFD",s.lower().replace("đ","d")).encode("ascii","ignore").decode())

def words_from_asr(path,model,asr_dir=None):
    if asr_dir and (asr_dir/(path.stem+".json")).exists():
        segs=json.loads((asr_dir/(path.stem+".json")).read_text())
        ws=[w for s in segs for w in s["words"]]
    else:
        segs,_=model.transcribe(decode(path,16000),language="vi",word_timestamps=True,beam_size=4,condition_on_previous_text=False)
        ws=[dict(word=w.word,start=w.start,end=w.end) for s in segs for w in s.words]
    out=[]
    for w in ws:
        # ASR viết 21 thành số; kịch bản và tiếng thực tế có 3 âm tiết.
        parts=["hai","mươi","mốt"] if w["word"].strip().strip(",.")=="21" else [w["word"].strip()]
        for n,p in enumerate(parts):
            a,b=w["start"],w["end"]; out.append((p,a+(b-a)*n/len(parts),a+(b-a)*(n+1)/len(parts)))
    return out

def align(path,text,model,asr_dir=None):
    expected=text.split(); raw=words_from_asr(path,model,asr_dir)
    a=[bare(x) for x in expected]; b=[bare(x[0]) for x in raw]
    seq=difflib.SequenceMatcher(None,a,b,autojunk=False)
    if seq.ratio()<.65:
        raise ValueError(f"{path}: không đủ khớp với kịch bản ({seq.ratio():.0%}), nghe lại; ASR: {' '.join(x[0] for x in raw)}")
    mapped=[None]*len(expected); review=[]
    for k,i,j,p,q in seq.get_opcodes():
        if k=="equal" or (k=="replace" and j-i==q-p):
            for ii,ww in zip(range(i,j),raw[p:q]):
                mapped[ii]=(ww[1],ww[2])
                if bare(expected[ii])!=bare(ww[0]): review.append((expected[ii],ww[0],round(ww[1],2)))
        else:
            review.append((" ".join(expected[i:j])," ".join(x[0] for x in raw[p:q]),raw[p][1] if p<len(raw) else None))
    # Cả ba bản bình có đủ âm tiết sau mở rộng số. Nếu xướng có chữ nhận dạng sai,
    # nội suy mốc từng chữ thiếu và ghi rõ để duyệt bằng tai.
    known=[i for i,x in enumerate(mapped) if x is not None]
    duration=len(decode(path))/SR
    starts=np.interp(np.arange(len(expected)),known,[mapped[i][0] for i in known])
    out=[]
    for i,w in enumerate(expected):
        start=float(starts[i])
        end=mapped[i][1] if mapped[i] else min(duration,start+.45,starts[i+1] if i+1<len(starts) else duration)
        end=max(start,min(float(end),duration))
        out.append(dict(text=w,start=round(start,3),end=round(end,3)))
    print(f"{path.name}: {duration:.3f}s | {len(expected)} âm tiết | khớp ASR {seq.ratio():.0%} | {len(review)} điểm cần nghe lại")
    for x in review: print("  nghe lại:",x)
    return out,review

def main():
    p=argparse.ArgumentParser(__doc__)
    p.add_argument("--hook",type=Path);p.add_argument("--binh",type=Path);p.add_argument("--chot",type=Path);p.add_argument("--tho",type=Path)
    p.add_argument("--model",default="small");p.add_argument("--asr-dir",type=Path)
    p.add_argument("--reuse-tho-timing",action="store_true",help="Khôi phục WAV xướng từ nguồn trùng tên/thời lượng và mốc đã soát trong audio/tho.json, parts.json")
    args=p.parse_args(); AUDIO.mkdir(exist_ok=True)
    from faster_whisper import WhisperModel
    need_asr=[x for x in [args.hook,args.binh,args.chot,None if args.reuse_tho_timing else args.tho] if x]
    model=None if not need_asr or (args.asr_dir and all((args.asr_dir/(f.stem+".json")).exists() for f in need_asr)) else WhisperModel(args.model,device="cpu",compute_type="int8",cpu_threads=5)
    sc=script(); parts_path=AUDIO/"parts.json"
    parts=json.loads(parts_path.read_text()) if parts_path.exists() else {}
    if any([args.hook,args.binh,args.chot]):
        assert all([args.hook,args.binh,args.chot]),"Cần cả 3 file hook/binh/chot"
        offset=0; merged=[]; allwords=[]; parts["binh"]={}
        for name,path,txt in (("hook",args.hook,sc["Hook"]),("binh",args.binh,sc["Bình"]),("chot",args.chot,sc["Chốt"]+" "+MOC_CU)):
            raw,review=align(path,txt,model,args.asr_dir); samples=decode(path)
            begin=len(allwords); sec=offset/SR
            allwords.extend(dict(text=w["text"],start=round(w["start"]+sec,3),end=round(w["end"]+sec,3)) for w in raw)
            parts["binh"][name]=dict(start=round(sec,6),end=round((offset+len(samples))/SR,6),word_start=begin,word_end=len(allwords),source=path.name,asr_check=review)
            merged += [samples,np.zeros(int(.25*SR),np.float32)];offset+=len(samples)+int(.25*SR)
        save_wave(AUDIO/"binh.wav",np.concatenate(merged)); (AUDIO/"binh.json").write_text(json.dumps(allwords,ensure_ascii=False,indent=2)+"\n")
    if args.reuse_tho_timing:
        assert args.tho, "Cần --tho tệp nguồn"
        rec=parts["tho"]; raw=json.loads((AUDIO/"tho.json").read_text())
        assert rec["source"]==args.tho.name and " ".join(w["text"] for w in raw)==sc["Xướng"], "Sai nguồn hoặc kịch bản"
        samples=decode(args.tho)
        duration=len(samples)/SR
        assert abs(duration-rec.get("source_duration",rec["end"]))<.06, "Nguồn khác thời lượng"
        end=rec.get("source_end",rec["end"])
        assert raw[-1]["end"]<=end<=duration+.001
        save_wave(AUDIO/"tho.wav",samples[:round(end*SR)])
        print(f"Khôi phục xướng {end:.3f}s từ {args.tho.name}; giữ nguyên mốc đã soát.")
    elif args.tho:
        raw,review=align(args.tho,sc["Xướng"],model,args.asr_dir)
        samples=decode(args.tho); save_wave(AUDIO/"tho.wav",samples)
        (AUDIO/"tho.json").write_text(json.dumps(raw,ensure_ascii=False,indent=2)+"\n")
        parts["tho"]=dict(start=0,end=round(len(samples)/SR,6),source=args.tho.name,asr_check=review)
    parts_path.write_text(json.dumps(parts,ensure_ascii=False,indent=2)+"\n")

if __name__=="__main__":main()
