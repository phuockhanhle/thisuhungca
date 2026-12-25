#!/usr/bin/env bash
# Chup thu vai khung hinh, ghep thanh <du-an>/xem.jpg: bash xem.sh <du-an> 0.5,2,4,8
set -euo pipefail
[ $# -eq 2 ] || { echo "Cach dung: bash xem.sh <du-an> <giay,giay,...>"; exit 1; }
DA="$(cd "$1" && pwd)"; T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
if ! npx --yes hyperframes@0.10.65 snapshot "$DA" --at "$2" --no-end --no-browser-gpu -o "$T" >"$T/log" 2>&1; then tail -20 "$T/log"; exit 1; fi
python3 - "$T" "$DA/xem.jpg" <<'E'
import cv2, glob, numpy as np, re, sys
f = sorted(glob.glob(sys.argv[1] + "/frame*.png"))
a = []
for x in f:
    im = cv2.resize(cv2.imread(x), (360, 640), interpolation=cv2.INTER_AREA)
    cv2.putText(im, re.search(r"at-(.+?)s\.png", x).group(1) + "s", (8, 630), 0, .6, (40, 40, 200), 2, cv2.LINE_AA)
    a.append(im)
while len(a) % min(5, len(f)):
    a.append(np.full_like(a[0], 255))
n = min(5, len(f))
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(a[i:i + n]) for i in range(0, len(a), n)]))
print("da ghi", sys.argv[2])
E
