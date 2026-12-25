# Chọn phông có đủ dấu tiếng Việt và đúng các chữ Hán cần dùng -> assets/fonts, fonts.css
import glob,re,shutil
from fontTools.ttLib import TTFont
css=''
han='天南萬古河山在正是修文偃武年詩史雄歌御製洞主題黎聖宗'
import os
seen=set()
for f in glob.glob('node_modules/@fontsource/lxgw-wenkai-tc/files/*-700-normal.woff2'):
    c=set(TTFont(f).getBestCmap()); hit=[x for x in han if ord(x) in c]
    if hit and not set(hit)<=seen:
        b=os.path.basename(f); shutil.copy(f,'assets/fonts/'+b); seen|=set(hit)
        css+=f"@font-face{{font-family:'KhacDa';font-weight:700;src:url(assets/fonts/{b}) format('woff2');unicode-range:{','.join('U+%X'%ord(x) for x in hit)}}}\n"
print('thiếu',set(han)-seen)
for fam,n,ws in(('Cormorant Garamond','cormorant-garamond',(700,)),('Bona Nova SC','bona-nova-sc',(700,))):
    st='italic' if fam.endswith(' I') else 'normal'
    for w in ws:
        for s,r in(('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'),('latin','U+0000-00FF,U+2013-2014,U+2018-201D,U+2026')):
            b=f'{n}-{s}-{w}-{st}.woff2'; shutil.copy(f'node_modules/@fontsource/{n}/files/{b}','assets/fonts/'+b)
            css+=f"@font-face{{font-family:'{fam}';font-weight:{w};src:url(assets/fonts/{b}) format('woff2');unicode-range:{r}}}\n"
open('fonts.css','w').write(css)
