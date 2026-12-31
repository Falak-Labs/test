#!/usr/bin/env python3
"""The voice of a skit (videos/_skit.js), one take per line:
   python3 skit.py <slug> <en|ar> --list                 the lines to voice: number, who, gap, voice text
   python3 skit.py <slug> <en|ar> line1.mp3 line2.mp3 ...  join them with the pauses, write videos/<slug>.words.json
Then: python3 make.py <slug> <lang> $OUT/<slug>-<lang>-voice.wav
Each line's start and end are exact (its own take), so the lips and captions of one speaker never slip onto another."""
import json, os, re, subprocess, sys, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', '/tmp/funny3d'); SR = 48000; SPEED = 1.12
slug, lang, parts = sys.argv[1], sys.argv[2], sys.argv[3:]
js = "import(process.argv[1]).then(m => console.log(JSON.stringify(m.default.lines[process.argv[2]])))"
lines = json.loads(subprocess.run(['node', '--input-type=commonjs', '-e', js, f'{HERE}/videos/{slug}.js', lang], check=True, capture_output=True, text=True).stdout)
if parts == ['--list']:
    for i, l in enumerate(lines, 1): print(i, l['who'], l['gap'], (l['tag'] + ' ' + l['text']).strip())
    sys.exit()
assert len(parts) == len(lines), f'{len(lines)} lines, {len(parts)} takes'

def take(mp3):   # one line, silence cut off both ends, every speaker at the same level
    raw = subprocess.run(['ffmpeg','-v','error','-i',mp3,'-ac','1','-ar',str(SR),'-f','f32le','-'], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy(); n = SR//100
    loud = np.array([np.sqrt(np.mean(x[i:i+n]**2)) for i in range(0, len(x)-n, n)])
    on = np.nonzero(loud > max(.006, loud.max()*.04))[0]
    x = x[max(0, on[0]-2)*n : (on[-1]+6)*n]
    x *= .12 / max(1e-6, np.sqrt(np.mean(x[np.abs(x) > .01]**2)))
    return np.clip(x, -.95, .95)

def weight(w): return len(re.sub(r'[^\w]|[\u064b-\u0652]', '', w)) + 1.6
words, sound, t = [], [], 0.0
for l, mp3 in zip(lines, parts):
    gap = np.zeros(int(SR * l['gap'] * SPEED), np.float32); sound.append(gap); t += len(gap)/SR
    x = take(mp3); dur = len(x)/SR; ws = l['text'].split(); total = sum(map(weight, ws)); at = t
    for w in ws:
        d = (dur - .05) * weight(w) / total; words.append([w, round(at, 3), round(at + d, 3)]); at += d
    sound.append(x); t += dur
wav = f'{OUT}/{slug}-{lang}-voice.wav'; os.makedirs(OUT, exist_ok=True)
with wave.open(wav, 'wb') as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.concatenate(sound)*32767).astype(np.int16).tobytes())
p = f'{HERE}/videos/{slug}.words.json'; d = json.load(open(p)) if os.path.exists(p) else {}
d[lang] = words; json.dump(d, open(p, 'w'), ensure_ascii=False)
print(f'{lang}: {len(words)} words, {t/SPEED:.1f} s in the video, {wav}')
