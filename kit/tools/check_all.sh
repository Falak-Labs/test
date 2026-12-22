#!/usr/bin/env bash
# All the slow pre-render checks of one episode, one after another through the CPU slots (about 12 minutes on a busy box).
#   tools/check_all.sh <kit>      run it in the background:  (setsid nohup tools/check_all.sh <kit> >/dev/null 2>&1 &)
# Writes out/checks/<kit>_{sweep,save,cover}_{en,ar}.txt and, last, out/checks/<kit>_done.txt.
# Read them with:  grep -v Fontconfig out/checks/<kit>_*.txt | cut -c1-250
#   sweep = a frame every 0.5 s in both languages (crashes, slow frames, anchors: "anchors: all found");
#   save  = save/restore balance of every frame ("balanced");
#   cover = the cover frame ("inside the grid crop").
KIT=$1
[ -n "$KIT" ] || { echo "usage: tools/check_all.sh <kit>"; exit 1; }
cd "$(dirname "$0")/.." || exit 1
OUT=out/checks
mkdir -p "$OUT"
rm -f "$OUT/${KIT}_done.txt"
tools/slot.sh python3 -I tools/v2_check.py "$KIT" sweep=0.5 nostills=1 > "$OUT/${KIT}_sweep_en.txt" 2>&1
tools/slot.sh python3 -I tools/v2_check.py "$KIT" lang=ar_sa sweep=0.5 nostills=1 > "$OUT/${KIT}_sweep_ar.txt" 2>&1
tools/slot.sh python3 -I tools/save_check.py "$KIT" > "$OUT/${KIT}_save_en.txt" 2>&1
tools/slot.sh python3 -I tools/save_check.py "$KIT" lang=ar_sa > "$OUT/${KIT}_save_ar.txt" 2>&1
tools/slot.sh python3 -I tools/make_cover.py "$KIT" > "$OUT/${KIT}_cover_en.txt" 2>&1
tools/slot.sh python3 -I tools/make_cover.py "$KIT" lang=ar_sa > "$OUT/${KIT}_cover_ar.txt" 2>&1
echo done > "$OUT/${KIT}_done.txt"
