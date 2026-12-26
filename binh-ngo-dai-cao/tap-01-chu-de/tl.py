from moc import *

BAI = dict(ten='Bình Ngô đại cáo', tac_gia='Nguyễn Trãi', dich='Bản dịch Ngô Tất Tố')
FPS = 30; DUR = 88.4
# mỗi đoạn: (giây đầu, giây cuối trong file giọng, giây đặt vào phim)
ST = [(0.0,5.10,10.0),(5.10,9.74,15.6),(9.74,19.95,20.95),(19.95,24.80,31.75)]
SB = [(0.10,3.72,0.05),(3.90,6.86,3.85),(7.03,9.0,6.95),(9.15,10.05,38.25),(10.16,11.0,39.85),
    (11.21,17.25,42.15),(17.50,25.03,48.75),(25.11,28.20,56.7),(28.37,31.68,60.15),(31.86,38.35,64.1),
    (38.53,41.72,71.2),(41.90,44.45,74.75)]
Tw = xep(doc("audio/tho.json"), ST)
SK = [(.15,2.75,78.6),(3.45,6.45,81.8)]   # câu kết thu riêng
Bw = xep(doc("audio/binh.json", den=44.5), SB) + xep(doc("audio/ket.json"), SK)

if __name__ == "__main__": in_ra(Bw, Tw)
