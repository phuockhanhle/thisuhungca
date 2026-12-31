# vẽ cả phim theo từng đoạn 8 giây; đoạn đã xong thì bỏ qua (xoá khung để vẽ lại)
for a in $(seq 0 8 103); do b=$((a+8)); [ $b -gt 103 ] && b=103.08; i=$(printf %05d $((a*24))); j=$(python3 -c "print('%05d'%(round($b*24)-1))"); [ -f out/3d/khung/$i.jpg ] && [ -f out/3d/khung/$j.jpg ] || python3 ve3d.py ve $a $b || exit 1; echo "xong $a-$b $(date +%T)"; done
