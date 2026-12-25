# Hình kiếm và bút trên nền đen để lấy mẫu hạt (tọa độ khung 1080x1920)
import cairocffi as C,math
def new():
    s=C.ImageSurface(C.FORMAT_RGB24,1080,1920); c=C.Context(s); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); return s,c
def P(c,pts,g,w=None,close=True):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    if close: c.close_path()
    c.set_source_rgb(g,g,g)
    if w: c.set_line_width(w); c.stroke()
    else: c.fill()
X=540
s,c=new()   # KIẾM: chuôi trên, mũi dưới
bl=[(X-30,850),(X-27,1430),(X,1540),(X+27,1430),(X+30,850)]
P(c,bl,.30); P(c,bl,1.,5); P(c,[(X,860),(X,1500)],.95,5,False)
c.save(); [P(c,[(X-9,870),(X-8,1380)],.6,2.5,False),P(c,[(X+9,870),(X+8,1380)],.6,2.5,False)]; c.restore()
# chắn tay hình mây
c.move_to(X-120,812);c.curve_to(X-128,850,X-78,868,X-46,846);c.curve_to(X-20,868,X+20,868,X+46,846);c.curve_to(X+78,868,X+128,850,X+120,812);c.curve_to(X+70,832,X+30,806,X,806);c.curve_to(X-30,806,X-70,832,X-120,812)
c.set_source_rgb(.8,.8,.8);c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(4);c.stroke()
P(c,[(X-20,806),(X-17,650),(X+17,650),(X+20,806)],.35);
for i in range(9): P(c,[(X-19,664+i*16),(X+19,676+i*16)],1.,4,False)
c.arc(X,622,32,0,7);c.set_source_rgb(.7,.7,.7);c.fill_preserve();c.set_source_rgb(1,1,1);c.set_line_width(5);c.stroke()
c.move_to(X+26,640);c.curve_to(X+110,690,X+60,760,X+92,830);c.set_line_width(4);c.stroke()
for i in range(9): P(c,[(X+92,830),(X+72+i*5,960+8*math.sin(i))],.75,3,False)
s.write_to_png('assets/kiem.png')
s,c=new()   # BÚT LÔNG: cán trên, ngòi dưới
P(c,[(X-17,640),(X-22,1230),(X+22,1230),(X+17,640)],.34);P(c,[(X-17,640),(X-22,1230)],1.,5,False);P(c,[(X+17,640),(X+22,1230)],1.,5,False);P(c,[(X-4,660),(X-6,1210)],.7,4,False)
for y in(700,712,960,1130,1142): P(c,[(X-20,y),(X+20,y)],1.,4,False)
P(c,[(X-17,640),(X-10,612),(X+10,612),(X+17,640)],.9)
c.arc(X,590,17,0,7);c.set_source_rgb(1,1,1);c.set_line_width(5);c.stroke()
P(c,[(X-27,1230),(X-33,1275),(X+33,1275),(X+27,1230)],.95)
def tip():
    c.move_to(X-33,1275);c.curve_to(X-66,1370,X-44,1450,X-2,1545);c.curve_to(X+44,1450,X+66,1370,X+33,1275);c.close_path()
tip();c.set_source_rgb(.42,.42,.42);c.fill()
for i in range(-6,7):
    c.move_to(X+i*5,1278);c.curve_to(X+i*9.5,1370,X+i*6.5,1450,X-2+i*.4,1540);c.set_source_rgb(.9,.9,.9);c.set_line_width(2.6);c.stroke()
tip();c.set_source_rgb(1,1,1);c.set_line_width(4);c.stroke()
s.write_to_png('assets/but.png')
