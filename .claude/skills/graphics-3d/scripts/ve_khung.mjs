// Vẽ khung bằng cách lấy thẳng hình từ canvas, không chụp màn hình: nhanh hơn HyperFrames chừng 1,4 lần và không phải mở lại trình duyệt mỗi đoạn.
// Chỉ dùng khi dự án không có chữ HTML (chữ phủ sau bằng canh.py). Gọi qua ve3d.py hoặc github.py, không gọi tay.
//   node ve_khung.mjs THU_MUC RA CHROME FPS CO CO_GPU  < danh sách số khung, cách nhau bằng khoảng trắng
import fs from "node:fs";import http from "node:http";import path from "node:path";import {createRequire} from "node:module";
const [,,DA,RA,CHROME,FPS,CO,GPU]=process.argv,ds=fs.readFileSync(0,"utf8").split(/\s+/).filter(Boolean).map(Number);
const bin=process.env.PATH.split(path.delimiter).find(p=>fs.existsSync(path.join(p,"hyperframes"))),pp=createRequire(path.join(bin,"../x.js"))("puppeteer-core");
const LOAI={".html":"text/html",".js":"text/javascript",".json":"application/json",".jpg":"image/jpeg",".png":"image/png",".ttf":"font/ttf"},goc=path.resolve(DA);
const sv=http.createServer((q,r)=>{const f=path.join(goc,decodeURIComponent(new URL(q.url,"http://x").pathname));if(!f.startsWith(goc+path.sep)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}r.writeHead(200,{"content-type":LOAI[path.extname(f)]||"application/octet-stream"});fs.createReadStream(f).pipe(r)});
await new Promise(o=>sv.listen(0,"127.0.0.1",o));
const mo=async()=>{const b=await pp.launch({executablePath:CHROME,headless:/headless-shell/.test(CHROME)?"shell":true,protocolTimeout:600000,args:["--no-sandbox","--ignore-gpu-blocklist","--enable-unsafe-swiftshader",...(GPU==="1"?(process.platform==="darwin"?["--use-angle=metal"]:["--enable-gpu"]):["--use-angle=swiftshader"])]}),p=await b.newPage();
 let loi=null;p.on("pageerror",e=>loi=e);await p.goto(`http://127.0.0.1:${sv.address().port}/index.html?co=${CO}`);
 await p.evaluate(async()=>{for(let i=0;i<600&&!(window.__hf?.buildReady?.scene);i++)await new Promise(o=>setTimeout(o,50));await window.__hf.buildReady.scene});if(loi)throw loi;
 if(await p.evaluate(()=>document.querySelectorAll(".chu").length))throw Error("dự án có chữ HTML, phải dùng HyperFrames");
 const may=await p.evaluate(()=>{const g=document.getElementById("c").getContext("webgl2"),e=g.getExtension("WEBGL_debug_renderer_info");return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):"?"});return{b,p,may}};
let m=await mo(),hong=0,a=Date.now();console.log("máy vẽ:",m.may);
for(let k=0;k<ds.length;k++){const i=ds[k],f=path.join(RA,String(i).padStart(5,"0")+".jpg");
 try{const s=await m.p.evaluate(t=>{veKhung(t);return document.getElementById("c").toDataURL("image/jpeg",.95)},i/+FPS);fs.writeFileSync(f+".tam",Buffer.from(s.slice(23),"base64"));fs.renameSync(f+".tam",f)}
 catch(e){if(++hong>3)throw e;console.log(`lỗi ở khung ${i}, mở lại trình duyệt: ${String(e).slice(0,120)}`);await m.b.close().catch(()=>{});m=await mo();k--;continue}
 if((k+1)%48===0||k===ds.length-1){const s=(Date.now()-a)/1000;console.log(`${k+1}/${ds.length} khung, ${(s/(k+1)).toFixed(2)} giây mỗi khung, còn ${Math.round(s/(k+1)*(ds.length-k-1)/60)} phút`)}}
await m.b.close();sv.close();
