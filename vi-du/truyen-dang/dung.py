# Sinh index.html: chữ hiện từng từ theo mốc giọng
fonts=open('fonts.css').read()
fonts=''.join(l+'\n' for l in fonts.splitlines() if any(k in l for k in('KhacDa','Bona Nova SC','Cormorant Garamond')))
# (vào, ra, [dòng: [(chữ, mốc)]], phiên âm, lớp)
def w(s,ts): return list(zip(s.split(),ts))
off=[2.29,2.57,2.93,2.95,3.63,4.03,0,0,7.01,7.23,8.15]
L=[
 (2.3,5.85,[w('Trăm sông hội tụ,',[.108,.428,.828,1.148]),w('biển mênh mang',[1.868,2.268,2.588])],off[0],'Cự tẩm uông dương triều bách xuyên'),
 (6.1,9.35,[w('Núi tựa quân cờ,',[3.628,4.028,4.348,4.668]),w('biếc trời xanh',[5.308,5.628,6.028])],off[1],'Loạn sơn kỳ bố bích liên thiên'),
 (9.9,13.05,[w('Thuở trước, chí hùng',[7.068,7.388,8.028,8.268]),w('còn bó buộc',[8.748,9.148,9.388])],off[2],'Tráng tâm sơ cảm Hàm tam cổ'),
 (13.2,16.75,[w('Ngày nay, quyền lớn',[10.348,10.668,11.308,11.628]),w('trải muôn phương',[12.108,12.508,12.828])],off[3],'Tín thủ dao đề Tốn nhị quyền'),
 (17.4,20.4,[w('Hùng binh hội tụ',[13.868,14.188,14.508,14.748]),w('quanh thiên tử',[15.148,15.468,15.788])],off[4],'Thần Bắc khu cơ sâm hổ lữ'),
 (20.6,23.9,[w('Biển Đông đã lặng',[16.668,16.988,17.388,17.628]),w('khói đao binh',[17.948,18.308,18.508])],off[5],'Hải Đông phong toại tức lang yên'),
 (31.9,34.85,[w('Trời Nam muôn thuở',[24.988,25.308,25.628,25.948]),w('còn non nước',[26.428,26.748,27.068])],off[8],None),
 (35.0,39.25,[[('Xếp',27.868),('võ,',28.188),('chấn',28.748+.92),('hưng',28.988+.92)],[('nghiệp',29.388+.92),('thái',29.748+.92),('bình',30.028+.92)]],off[9],None),
]
h='';js=''
for n,(a,b,rows,o,pa) in enumerate(L):
    k=0;s=''
    for r in rows:
        s+='<div class="d">'
        for x,m in r: s+=f'<span id="w{n}_{k}">{x}</span> '; js+=f'c("#w{n}_{k}",{m+o-.07:.3f});'; k+=1
        s+='</div>'
    if pa: s+=f'<div class="pa" id="p{n}">{pa}</div>'; js+=f'tl.fromTo("#p{n}",{{opacity:0,y:10}},{{opacity:.95,y:0,duration:.7,ease:"power2.out"}},{a+.35:.2f});'
    h+=f'<div id="l{n}" class="v clip" data-start="{a}" data-duration="{b-a:.2f}" data-track-index="{1+n%2}"><div id="g{n}">{s}</div></div>\n'
    js+=f'tl.to("#g{n}",{{opacity:0,y:-14,filter:"blur(8px)",duration:.38,ease:"power1.in"}},{b-.42:.2f});\n'
# hai câu Hán: phiên âm dưới vách đá
for n,(a,b,txt,ts,o) in enumerate(((25.05,31.45,'Thiên Nam vạn cổ hà sơn tại',[19.468,19.708,20.108,20.428,20.828,21.148,21.428],5.73),(28.05,31.45,'Chính thị tu văn yển vũ niên',[22.188,22.428,22.908,23.148,23.548,23.868,24.108],6.01))):
    s=''.join(f'<span id="h{n}_{i}">{x}</span> ' for i,x in enumerate(txt.split()))
    js+=''.join(f'c("#h{n}_{i}",{m+o-.07:.3f});' for i,m in enumerate(ts))
    h+=f'<div id="hl{n}" class="hv hv{n} clip" data-start="{a}" data-duration="{b-a:.2f}" data-track-index="{3+n}"><div id="hg{n}">{s}</div></div>\n'
    js+=f'tl.to("#hg{n}",{{opacity:0,filter:"blur(6px)",duration:.4}},{b-.42:.2f});\n'
open('index.html','w').write(f'''<!doctype html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<title>Đề vách núi Truyền Đăng</title>
<script src="lib/gsap.min.js"></script>
<style>
{fonts}*{{margin:0;box-sizing:border-box}}
#root,canvas{{position:absolute;inset:0;width:1080px;height:1920px;overflow:hidden;background:#000}}
.v{{position:absolute;left:0;width:1080px;top:196px;text-align:center;color:#f8e9c4}}
.d{{font:700 85px/1.18 'Bona Nova SC',serif;white-space:nowrap;text-shadow:0 0 34px rgba(0,8,10,.85),0 3px 10px rgba(0,8,10,.75)}}
.d span,.hv span{{display:inline-block;opacity:0}}
.pa{{margin-top:22px;font:700 45px/1.2 'Cormorant Garamond',serif;letter-spacing:.01em;color:#efc873;text-shadow:0 0 18px #000,0 2px 6px #000}}
.hv{{position:absolute;left:0;width:1080px;text-align:center;font:700 57px/1.2 'Bona Nova SC',serif;color:#f8e3b0;text-shadow:0 0 26px #000,0 0 12px #000,0 3px 8px #000}}
.hv0{{top:1412px}}.hv1{{top:1490px}}
.mo{{position:absolute;left:0;width:1080px;top:1240px;text-align:center;color:#f8e9c4}}
.mo b{{display:block;font:700 76px/1.18 'Bona Nova SC',serif;text-shadow:0 0 34px #000,0 3px 12px #000}}
.mo i{{display:block;font:700 50px/1.3 'Cormorant Garamond',serif;color:#efc873;text-shadow:0 0 20px #000,0 2px 8px #000}}
.kt{{position:absolute;left:0;width:1080px;top:176px;text-align:center;color:#fff3d4}}
.kt .han{{font:700 58px/1 'KhacDa',serif;letter-spacing:.32em;text-indent:.32em;color:#f3cf7e;text-shadow:0 0 26px rgba(20,10,0,.9),0 2px 8px rgba(20,10,0,.8)}}
.kt .ten{{margin-top:28px;font:700 100px/1.1 'Bona Nova SC',serif;text-shadow:0 0 40px rgba(20,10,0,.85),0 3px 12px rgba(20,10,0,.8)}}
.kt .tg{{margin-top:20px;font:700 60px/1.25 'Cormorant Garamond',serif;text-shadow:0 0 24px rgba(20,10,0,.95),0 2px 8px rgba(20,10,0,.9)}}
.kt .dc{{margin-top:6px;font:700 46px/1.3 'Cormorant Garamond',serif;color:#ffe9b8;text-shadow:0 0 5px rgba(20,8,0,.9),0 2px 14px rgba(20,8,0,.9)}}
.trien{{position:absolute;left:482px;top:738px;width:116px;height:116px;border-radius:12px;background:#a81f14;color:#fbe8c8;font:700 44px/49px 'KhacDa',serif;box-shadow:0 4px 26px rgba(60,10,0,.6);padding:9px;writing-mode:vertical-rl;letter-spacing:.06em}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="45.5" data-width="1080" data-height="1920" data-fps="24">
  <canvas id="c" width="1080" height="1920"></canvas>
  <div id="mo" class="mo clip" data-start="0.35" data-duration="2.0" data-track-index="1"><div id="mog"><b>Hạ Long, 1468</b><i>Vua mài đá, đề thơ lên vách núi</i></div></div>
{h}  <div id="kt" class="kt clip" data-start="39.6" data-duration="5.9" data-track-index="5"><div id="k0" class="han">御製天南洞主題</div><div id="k1" class="ten">Đề vách núi<br>Truyền Đăng</div><div id="k2" class="tg">Lê Thánh Tông · 1468</div><div id="k3" class="dc">Thơ khắc trên núi Bài Thơ, Hạ Long<br>Phóng dịch: Thi Sử Hùng Ca</div></div>
  <div id="tr" class="trien clip" data-start="41.3" data-duration="4.2" data-track-index="6">詩史雄歌</div>
  <audio id="a" src="assets/mix.wav" data-start="0" data-duration="45.5" data-track-index="9" data-volume="1"></audio>
</div>
<script>
const tl=gsap.timeline({{paused:true}});
const c=(s,t)=>tl.fromTo(s,{{opacity:0,y:16,filter:"blur(12px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.42,ease:"power2.out"}},t);
tl.fromTo("#mog",{{opacity:0,filter:"blur(10px)"}},{{opacity:1,filter:"blur(0px)",duration:.4}},.35).to("#mog",{{opacity:0,duration:.35}},1.98);
{js}["#k0","#k1","#k2","#k3"].forEach((s,i)=>tl.fromTo(s,{{opacity:0,y:18,filter:"blur(12px)"}},{{opacity:1,y:0,filter:"blur(0px)",duration:.8,ease:"power2.out"}},39.7+i*.42));
tl.fromTo("#tr",{{opacity:0,scale:1.7,rotation:-5}},{{opacity:1,scale:1,rotation:-3,duration:.28,ease:"power3.in"}},41.45);
tl.to(["#kt","#tr"],{{opacity:0,duration:.6}},44.8);
window.__timelines={{main:tl}};
</script>
<script type="module" src="lib/scene.js"></script>
</body>
</html>''')
