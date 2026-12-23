#!/bin/bash
# The Dark Told Me: set up an empty Higgsfield sandbox for chat renders (its files are removed 24 h after the last use).
#   curl -fsSL https://raw.githubusercontent.com/Falak-Labs/test/main/kit/drawn/dark/setup.sh | bash
# Then, for a story file <word>-<lang>.json (see the other *.json files in this folder):
#   cd /home/user/draw && curl -fsSL -o <word>-<lang>.json $R/kit/drawn/dark/<word>-<lang>.json   (or write it there)
#   put the voice line next to it as v.mp3 (one story per folder when two stories have a voice line)
#   python3 dchat.py <word>-<lang>.json && python3 -I gate.py chat-<word>-<lang>.mp4 --project dark --lang ar --kind chat --title "<its title>"
set -e
R=https://raw.githubusercontent.com/Falak-Labs/test/${REF:-main}
mkdir -p /home/user/draw/fonts && cd /home/user/draw
curl -fsSL -o chat.py "$R/kit/drawn/chat.py"
curl -fsSL -o dchat.py "$R/kit/drawn/dark/dchat.py"
curl -fsSL -o gate.py "$R/kit/gate/gate.py"
for f in Poppins-Black.ttf Poppins-Bold.ttf; do curl -fsSL -o "fonts/$f" "$R/kit/fonts/$f"; done
for f in Tajawal-ExtraBold.ttf Tajawal-Bold.ttf; do curl -fsSL -o "fonts/$f" "$R/kit/fonts/ar/$f"; done
python3 - <<'PY'
import sys
sys.path.insert(0, '/home/user/draw')
from PIL import features
assert features.check('raqm'), 'Pillow has no raqm: Arabic would be drawn unjoined. pip install --upgrade pillow'
import numpy, chat
chat.font('Tajawal-ExtraBold.ttf', 40); chat.font('Poppins-Black.ttf', 40)
print('SETUP OK: /home/user/draw is ready (chat.py, dchat.py, gate.py, 4 fonts)')
PY
