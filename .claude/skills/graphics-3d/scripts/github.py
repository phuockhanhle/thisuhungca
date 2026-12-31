#!/usr/bin/env python3
"""Nhờ GitHub vẽ phim: 20 máy cùng lúc. Dùng khi máy đang làm không có GPU (iPad, phiên Claude trên web).

  github.py gui DU_AN TEN [--sang] [--fps 30] [--tu 0 --den 3]   gửi đi vẽ. DU_AN là thư mục có canh.json (với video bình thơ: out/3d)
  github.py cho TEN                       chờ vẽ xong, in tình trạng và địa chỉ tải
  github.py lay TEN RA.mp4                tải về (mạng của phiên phải cho phép kho lưu của GitHub)
  github.py ghep HINH.mp4 TIENG.wav RA.mp4      phim graphics-3d: ghép tiếng, không nén lại hình
  github.py khung HINH.mp4 DU_AN          video bình thơ: tách thành DU_AN/khung/00000.jpg cho canh.py

GitHub tự gọi: github.py chia RA | ve PHIM SO TU DEN RA | noi THU_MUC_DOAN RA.mp4
Chi tiết: references/xuat-github.md"""
import json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

DAY = Path(__file__).resolve().parent; REPO = DAY.parents[3]; TS = DAY.parents[1] / "shared/assets"; KET = TS / "chu-ky-cuoi.mp4"; MAY = 20      # gói GitHub Free chạy 20 việc cùng lúc
GUI = Path(".github/xuat"); KHO = "refs/heads/xuat/"


def loi(s): sys.exit("LỖI: " + s)
def chay(*a, **k): return subprocess.run([str(x) for x in a], check=True, text=True, **k)
def ra_chu(*a, **k): return chay(*a, capture_output=True, **k).stdout.strip()
def dem(f): return int(ra_chu("ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f).strip(","))
def ten_repo(): return re.search(r"[:/]([^/:]+/[^/]+?)(?:\.git)?$", ra_chu("git", "remote", "get-url", "origin", cwd=REPO))[1]
def api(p, *a): return ra_chu("gh", "api", f"repos/{ten_repo()}/{p}", *a)


# ---------- ở máy mình
def gui(da, ten, *co):
    """đẩy lên nhánh xuat/TEN một bản chụp chỉ gồm skill và phim này, không kèm lịch sử, không kèm tiếng; không đụng nhánh đang làm"""
    sys.path.insert(0, str(DAY)); import dung
    o = dict(zip(co[::1], co[1::1])); da = Path(da).resolve(); K = json.loads((da / "canh.json").read_text(encoding="utf-8")); chu = bool(K.get("chu"))
    if not re.fullmatch(r"[a-z0-9-]+", ten): loi("TEN chỉ gồm chữ thường không dấu, số và gạch ngang, ví dụ tap-9")
    q = json.loads((da / "so.json").read_text()) if (da / "so.json").exists() else {}
    if q.get("dau_van") != dung.dau_van(da) or q.get("hong"): loi(f"chưa qua cửa so cả phim. Chạy: dung.py so {da}")
    t = Path(tempfile.mkdtemp()); g = t / GUI; (g / "images").mkdir(parents=True); shutil.copy(da / "canh.json", g)
    if K.get("bang_mau"): shutil.copy(da / K["bang_mau"], g / "bang-mau.json"); K["bang_mau"] = "bang-mau.json"
    anh = {c[k] for c in K["canh"] for k in ("anh", "troi") if isinstance(c.get(k), str)} | {h["anh"] for x in K.get("hat", []) for h in x["hinh"] if h.get("anh")} | {h["anh"] for h in K.get("hat_khoi", [])}
    for c in K["canh"]:
        for k in ("tam", "vat", "rai"):
            for v in c.get(k) or []: anh |= set(v["tranh"]) if isinstance(v.get("tranh"), list) else {v["tranh"]} if v.get("tranh") else set()
    for a in anh:
        f = next((x for x in [da / "images", *(REPO / y for y in ([K["kho_anh"]] if isinstance(K.get("kho_anh"), str) else K.get("kho_anh", [])))] for x in (x / f"{a}.jpg", x / f"{a}.png") if x.exists()), None)
        if f: shutil.copy(f, g / "images"); s = f.with_name(f"{a}.sau.png"); s.exists() and shutil.copy(s, g / "images")      # không thấy: ảnh có sẵn trong skill
    K.pop("kho_anh", None); (g / "canh.json").write_text(json.dumps(K, ensure_ascii=False), encoding="utf-8")
    (g / "viec.json").write_text(json.dumps(dict(loai="phim" if chu else "khung", fps=int(o.get("--fps", 30 if chu else K.get("fps", 24))), tu=float(o.get("--tu", 0)), den=float(o.get("--den", 0)), logo="sang" if "--sang" in co else "toi", luc=time.time())))
    for f in ra_chu("git", "ls-files", "--cached", "--others", "--exclude-standard", ".claude/skills/graphics-3d", ".claude/skills/graphics-image/scripts", ".claude/skills/shared", ".github/workflows/xuat-phim.yml", cwd=REPO).splitlines():
        if (REPO / f).exists() and not f.endswith((".mp3", ".wav")): (t / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(REPO / f, t / f)
    if not (t / ".github/workflows/xuat-phim.yml").exists(): loi("repo chưa có .github/workflows/xuat-phim.yml")
    tieng = [str(x) for x in t.rglob("*") if x.suffix in (".mp3", ".wav", ".m4a")]
    if tieng: loi("có file tiếng trong gói gửi đi: " + ", ".join(tieng))
    E = dict(os.environ, GIT_INDEX_FILE=str(t / ".chi-muc"), GIT_WORK_TREE=str(t), GIT_DIR=ra_chu("git", "rev-parse", "--absolute-git-dir", cwd=REPO))
    chay("git", "add", "-f", ".github", ".claude", cwd=t, env=E); cay = ra_chu("git", "write-tree", cwd=t, env=E); sha = ra_chu("git", "commit-tree", cay, "-m", f"Xuất {ten} (nhánh tạm, không merge)", cwd=REPO)
    chay("git", "push", "--force", "-q", "origin", f"{sha}:{KHO}{ten}", cwd=REPO, stderr=subprocess.DEVNULL); shutil.rmtree(t)
    print(f"Đã gửi {'phim có chữ' if chu else 'khung 3D'} lên nhánh xuat/{ten}. Xem: https://github.com/{ten_repo()}/actions\nChờ kết quả: github.py cho {ten}")


def luot(ten):
    sha = ra_chu("git", "ls-remote", "origin", KHO + ten, cwd=REPO)[:40]
    if not sha: loi(f"không có nhánh xuat/{ten}")
    for _ in range(12):
        r = json.loads(api(f"actions/runs?head_sha={sha}"))["workflow_runs"]
        if r: return r[0]
        time.sleep(5)
    loi("GitHub chưa nhận việc, xem tab Actions")


def cho(ten, toi_da=9 * 60):
    a = time.time(); r = luot(ten)
    while r["status"] != "completed" and time.time() - a < float(toi_da): time.sleep(15); r = json.loads(api(f"actions/runs/{r['id']}"))
    v = json.loads(api(f"actions/runs/{r['id']}/jobs?per_page=100"))["jobs"]; d = [x for x in v if x["name"].startswith("Đoạn")]; print(f"{r['status']} {r['conclusion'] or ''}: xong {sum(x['conclusion'] == 'success' for x in d)}/{len(d)} đoạn. {r['html_url']}")
    for x in v:
        if x["conclusion"] == "failure": print("hỏng:", x["name"], x["html_url"])
    if r["status"] != "completed": print(f"Chưa xong, gọi lại: github.py cho {ten}"); return
    if r["conclusion"] == "success": print("Tải: github.py lay, hoặc mở địa chỉ trên, mục Artifacts, bấm `hinh`")


def lay(ten, ra):
    r = luot(ten); a = [x for x in json.loads(api(f"actions/runs/{r['id']}/artifacts"))["artifacts"] if x["name"] == "hinh"]
    if not a: loi("chưa có phim, chạy: github.py cho " + ten)
    t = Path(tempfile.mkdtemp())
    with open(t / "h.zip", "wb") as f: k = subprocess.run(["gh", "api", f"repos/{ten_repo()}/actions/artifacts/{a[0]['id']}/zip"], stdout=f, stderr=subprocess.PIPE, text=True)
    if k.returncode: loi(f"không tải được. Mở {r['html_url']}, mục Artifacts, bấm `hinh` rồi đưa file vào đây. Muốn tự tải thì người dùng phải cho phép *.blob.core.windows.net trong cài đặt mạng của Claude.\n{k.stderr[-300:]}")
    chay("unzip", "-q", "-o", t / "h.zip", "-d", t); shutil.move(t / "hinh.mp4", ra); shutil.rmtree(t); print("Đã tải", ra, f"{os.path.getsize(ra) / 1e6:.0f} MB")


def ghep(hinh, tieng, ra):
    sys.path.insert(0, str(DAY.parents[1] / "shared/scripts")); import cong_cu
    a = cong_cu.dai(hinh) - cong_cu.dai(KET); b = cong_cu.dai(tieng)
    if abs(a - b) > .1: print(f"CHÚ Ý: hình {a:.2f} giây (không kể chữ ký), tiếng {b:.2f} giây. Phim thử thì không sao, phim thật thì có gì đó sai")
    fc = f"[1:a]aresample=48000,aformat=channel_layouts=stereo,alimiter=limit=0.84:level=0,apad,atrim=duration={a}[p];[2:a]aresample=48000,aformat=channel_layouts=stereo[k];[p][k]concat=n=2:v=0:a=1[t]"
    chay("ffmpeg", "-y", "-v", "error", "-i", hinh, "-i", tieng, "-i", KET, "-filter_complex", fc, "-map", "0:v", "-map", "[t]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", ra); cong_cu.kiem(str(ra))


def khung(hinh, da):
    K = json.loads((Path(da) / "canh.json").read_text(encoding="utf-8")); can = round(K["thoi_luong"] * K.get("fps", 24)) - 1; co = dem(hinh); k = Path(da) / "khung"
    if co < can: loi(f"phim tải về có {co} khung, cần {can}: có phải bản thử, hay canh.json đã đổi?")
    k.mkdir(exist_ok=True); (k / "NHAP").unlink(missing_ok=True); chay("ffmpeg", "-y", "-v", "error", "-i", hinh, "-start_number", "0", "-q:v", "2", k / "%05d.jpg"); print(f"Đã tách {co} khung vào {k}. Tiếp: dung.py xuat")


# ---------- ở máy của GitHub
def viec(): return json.loads((REPO / GUI / "viec.json").read_text())


def chia_doan(tu, den, may=MAY):
    """mốc cắt nằm trên nửa giây, để khớp đúng khung ở 24, 30 và 60 hình/giây; đoạn cuối giữ phần lẻ"""
    n = int((den - tu) * 2); may = max(1, min(may, n)); m = [tu + round(i * n / may) / 2 for i in range(may)] + [den]
    return [dict(so=f"{i:02d}", tu=m[i], den=m[i + 1]) for i in range(may)]


def chia(ra):
    v = viec(); ra = Path(ra); shutil.copytree(REPO / GUI, ra); chay(sys.executable, DAY / "dung.py", "xay", ra); shutil.rmtree(ra / "images")
    dai = float(json.loads((ra / "canh.json").read_text(encoding="utf-8"))["thoi_luong"]); den = min(dai, v["den"] or dai); d = chia_doan(v["tu"], den); print(v["loai"], f"{v['tu']:g}-{den:g} giây, {v['fps']} hình/giây, {len(d)} đoạn")
    if os.environ.get("GITHUB_OUTPUT"): open(os.environ["GITHUB_OUTPUT"], "a").write(f"doan={json.dumps(d)}\n")


def so_khung(d, fps): return round(d["den"] * fps) - round(d["tu"] * fps)


def ve(phim, so, tu, den, ra):
    v = viec(); ra = Path(ra); ra.mkdir(parents=True, exist_ok=True); f = ra / f"{so}.mp4"; tu, den, fps = float(tu), float(den), v["fps"]
    sys.path.insert(0, str(DAY)); import dung
    if v["loai"] == "phim": chay("npx", "--yes", dung.HF, "render", phim, "--fps", fps, "--crf", "13", "--start", tu, "--end", den, "--no-browser-gpu", "--quiet", "-o", f.resolve())
    else:
        t = Path(tempfile.mkdtemp()); a = round(tu * fps); ds = list(range(a, round(den * fps)))
        if not dung.ve_thang(phim, t, ds, fps): loi("không vẽ được khung")
        chay("ffmpeg", "-y", "-v", "error", "-framerate", fps, "-start_number", a, "-i", t / "%05d.jpg", "-frames:v", len(ds), "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", f)
    co, can = dem(f), so_khung(dict(tu=tu, den=den), fps); print(f"đoạn {so}: {co} khung")
    if co != can: loi(f"đoạn {so} có {co} khung, đáng ra {can}")


def noi(thu_muc, ra):
    v = viec(); fps = v["fps"]; d = json.loads(os.environ["DOAN"]); fs = [Path(thu_muc) / f"{x['so']}.mp4" for x in d]; thieu = [f.name for f in fs if not f.exists()]
    if thieu: loi("thiếu đoạn " + ", ".join(thieu))
    for x, f in zip(d, fs):
        if dem(f) != so_khung(x, fps): loi(f"đoạn {x['so']} có {dem(f)} khung, đáng ra {so_khung(x, fps)}: hình sẽ lệch tiếng")
    ds = Path(thu_muc) / "ds.txt"; ds.write_text("".join(f"file '{f.resolve()}'\n" for f in fs)); vao = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", ds]
    if v["loai"] == "khung": chay(*vao, "-c", "copy", "-movflags", "+faststart", ra)
    else:
        logo = TS / ("logo-goc-nen-sang.png" if v["logo"] == "sang" else "logo-goc-1080x1920.png")
        fc = f"[0:v]setsar=1,format=yuv420p[a];[a][1:v]overlay=0:0,format=yuv420p,setpts=N/{fps}/TB[p];[2:v]scale=1080:1920,setsar=1,fps={fps},format=yuv420p[k];[p][k]concat=n=2:v=1:a=0[v]"
        chay(*vao, "-i", logo, "-i", KET, "-filter_complex", fc, "-map", "[v]", "-r", fps, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", ra)
    print(f"Đã nối {len(fs)} đoạn, {dem(ra)} khung, {os.path.getsize(ra) / 1e6:.0f} MB")


if __name__ == "__main__":
    L = dict(gui=(gui, 2), cho=(cho, 1), lay=(lay, 2), ghep=(ghep, 3), khung=(khung, 2), chia=(chia, 1), ve=(ve, 5), noi=(noi, 2)); a = sys.argv[1:]
    if not a or a[0] not in L or len(a) - 1 < L[a[0]][1]: sys.exit(__doc__)
    L[a[0]][0](*a[1:])
