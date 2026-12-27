#!/usr/bin/env bash
# Tao du an video moi: bash moi.sh <thu-muc-du-an> [file-canh.json mau]
# Can: node 22.19+, python3, gcc, ffmpeg, git. Lan dau tai khoang 30 MB tranh nui va thu vien.
set -euo pipefail
[ $# -ge 1 ] || { echo "Cach dung: bash moi.sh <thu-muc-du-an> [canh.json mau]"; exit 1; }
GOC="$(cd "$(dirname "$0")/.." && pwd)"
CANH="$(realpath "${2:-$GOC/examples/cao-tat-thi-chung.json}")"
KHO="${THUY_MAC_KHO:-$HOME/.cache/thuy-mac}"
mkdir -p "$KHO" "$1"
DA="$(cd "$1" && pwd)"
[ -e "$DA/canh.json" ] && { echo "$DA da co canh.json, khong ghi de"; exit 1; }

for c in node npm python3 gcc ffmpeg git; do command -v $c >/dev/null || { echo "Thieu $c"; exit 1; }; done
python3 -c "import numpy, cv2" 2>/dev/null || { echo "Thieu thu vien Python: pip install numpy opencv-python-headless"; exit 1; }

# Tranh nui muc, giot muc, vet toe: OpenShanshui (MIT, (c) 2026 Flowith), ghim dung mot phien ban
SHA=a468ff02c67ef5e705d9072b2dd2dfb31346e6f4
if [ ! -f "$KHO/openshanshui/splash.png" ]; then
  T="$KHO/tai.$$"; git init -q "$T"
  git -C "$T" remote add origin https://github.com/flowith-ai/OpenShanshui
  git -C "$T" sparse-checkout set --no-cone '/peaks/*_ink_L1.png' /drop.png /splash.png /LICENSE /NOTICE
  git -C "$T" fetch -q --depth 1 --filter=blob:none origin $SHA
  git -C "$T" checkout -q FETCH_HEAD
  rm -rf "$KHO/openshanshui"; mv "$T" "$KHO/openshanshui"
fi

# Nui da voi kieu Viet Nam, ve bang code, dung chung cho moi du an
if [ ! -f "$KHO/da-voi/dv8.png" ]; then
  python3 -c "import cairocffi" 2>/dev/null || { echo "Thieu thu vien Python: pip install cairocffi"; exit 1; }
  echo "Ve kho nui da voi (chi lan dau)"; python3 "$GOC/scripts/nui_da_voi.py" "$KHO/da-voi" >/dev/null
fi

# three.js (MIT), GSAP (giay phep rieng), phong chu Cormorant Garamond va Be Vietnam Pro (OFL)
if [ ! -f "$KHO/js/node_modules/three/build/three.core.js" ] || [ ! -d "$KHO/js/node_modules/@fontsource/cormorant-garamond" ]; then
  mkdir -p "$KHO/js"
  npm install --silent --no-audit --no-fund --prefix "$KHO/js" three@0.188.0 gsap@3.15.1 @fontsource/cormorant-garamond@5.3.1 @fontsource/be-vietnam-pro@5.3.1
fi
N="$KHO/js/node_modules"
mkdir -p "$DA/lib" "$DA/assets" "$DA/paintings"
cp "$GOC/template/lib/scene.js" "$N/three/build/three.module.js" "$N/three/build/three.core.js" "$N/gsap/dist/gsap.min.js" "$DA/lib/"
for b in latin vietnamese; do
  cp "$N/@fontsource/cormorant-garamond/files/cormorant-garamond-$b-700-normal.woff2" "$N/@fontsource/be-vietnam-pro/files/be-vietnam-pro-$b-500-normal.woff2" "$DA/assets/"
done
cp "$CANH" "$DA/canh.json"
echo "Xong: $DA"
echo "Sua canh.json, roi chay: python3 $GOC/scripts/dung_tranh.py $DA"
