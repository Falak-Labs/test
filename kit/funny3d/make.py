#!/usr/bin/env python3
"""Make one funny 3D video:  python3 make.py <slug> <en|ar> <voice.mp3> [--stills]

Needs videos/<slug>.js, videos/<slug>.words.json ({"en": [[word, start, end], ...], "ar": [...]}, the voice's own
seconds), ffmpeg, numpy, node with Playwright. --stills renders one still per shot and a sheet to look at first.
Output: $OUT (default /tmp/funny3d)/<slug>-<lang>.mp4 and <slug>-<lang>-shots.jpg. Exit 1 if a check fails.
"""
import json, os, subprocess, sys, wave
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('OUT', '/tmp/funny3d'); SR = 48000
slug, lang, voice = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3])
os.makedirs(OUT, exist_ok=True)

def sh(*a, **k): return subprocess.run(a, check=True, **k)
if not os.path.isdir(os.path.join(HERE, 'node_modules/three')):
    sh('npm', 'ci', '--silent', cwd=HERE)

run = subprocess.run(['node', os.path.join(HERE, 'run.js'), slug, lang, 'stills' if '--stills' in sys.argv else 'video', OUT])
if run.returncode: sys.exit('FAIL: the render stopped (see the error above)')
info = json.load(open(f'{OUT}/{slug}-{lang}.json'))
for b in info['bad']: print('FAIL  framing: ' + b)
if slug.startswith('long-') and info['talks'] < 10: print(f"WARN  only {info['talks']} beats have a talking person: add say=<who> to the shots of quoted lines (README, long story)")
if '--stills' in sys.argv:
    print(f"LOOK  {OUT}/{slug}-{lang}-shots.jpg ({info['shots']} shots, {info['duration']:.1f} s)")
    sys.exit(1 if info['bad'] else 0)

# sound: the voice at 1.12 (Ahmad's pace) plus the video's few synthesised effects
def tone(n): return np.arange(int(SR*n))/SR
def fx(k):
    if k=='pop': x=tone(.12); return np.sin(2*np.pi*(500*x+1800*x*x))*np.exp(-x*30)*.5
    if k=='thud': x=tone(.35); return np.sin(2*np.pi*70*x)*np.exp(-x*11)*.8
    if k=='ship': x=tone(.9); return (np.sin(2*np.pi*110*x)+.6*np.sin(2*np.pi*138*x))*np.minimum(1,x*12)*np.minimum(1,(.9-x)*6)*.25
    if k=='horn': x=tone(.45); return (np.sign(np.sin(2*np.pi*330*x))+np.sign(np.sin(2*np.pi*415*x)))*((x<.16)|(x>.24))*.08
    if k=='coo': x=tone(.5); return np.sin(2*np.pi*(380*x+6*np.sin(2*np.pi*9*x)))*np.sin(np.pi*x/.5)*.25
    if k=='whoa': x=tone(.8); n=np.random.default_rng(3).standard_normal(len(x)); return np.convolve(n,np.ones(24)/24,'same')*np.sin(np.pi*x/.8)*.5
    if k=='slide': x=tone(.9); return np.sin(2*np.pi*(700*x-260*x*x))*np.minimum(1,(.9-x)*5)*.2
    if k=='whistle': x=tone(.5); return np.sin(2*np.pi*(2300*x+8*np.sin(2*np.pi*28*x)))*np.minimum(1,(.5-x)*12)*.25
    if k=='coin': x=tone(.3); return (np.sin(2*np.pi*1975*x)+np.sin(2*np.pi*2637*x))*np.exp(-x*14)*.2
    sys.exit(f'FAIL: unknown sound effect "{k}"')
raw = sh('ffmpeg','-v','error','-i',voice,'-af','atempo=1.12','-ac','1','-ar',str(SR),'-f','f32le','-', capture_output=True).stdout
v = np.frombuffer(raw, np.float32); mix = np.zeros(int(SR*info['duration'])); n = min(len(v), len(mix)); mix[:n] = v[:n]
for at, k in info['sfx']:
    s = fx(k); i = int(at*SR); j = min(len(mix), i+len(s)); mix[i:j] += s[:j-i]*.45
wav = f'{OUT}/{slug}-{lang}.wav'
with wave.open(wav, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
mp4 = f'{OUT}/{slug}-{lang}.mp4'
sh('ffmpeg','-v','error','-y','-i',f'{OUT}/{slug}-{lang}-silent.mp4','-i',wav,'-c:v','copy','-af','loudnorm=I=-15:TP=-1.5,alimiter=limit=0.79:level=false','-ar','48000','-c:a','aac','-b:a','160k','-shortest',mp4)
d = info['duration']
lo, hi = (240, 360) if slug.startswith('long-') else (12, 20) if info.get('headline') else (22, 36)   # long story about 5 minutes; a headline short is 12 to 18 s
if not lo <= d <= hi: print(f'FAIL  length {d:.1f} s ({lo} to {hi}): change the script')
print(('GATE: FAIL ' if info['bad'] or not lo <= d <= hi else 'MADE ') + mp4)
sys.exit(1 if info['bad'] or not lo <= d <= hi else 0)
