"""Dark Told Me drawn chat-horror episode from a JSON spec (Dec 16 2026). python3 dchat.py spec.json
Empty sandbox: `curl -fsSL https://raw.githubusercontent.com/Falak-Labs/test/main/kit/drawn/dark/setup.sh | bash` puts this file, chat.py, the fonts
and the quality gate in /home/user/draw. Rules for stories, lengths and endings: /mnt/project-files/growth/playbook/dark.md (growth lead).
RULES since Dec 23: hook [] (cold open: bubbles at 0.0, before 1.0 and before 2.0 s), 30-45 s, total = glitch + 3.4 (a short end card).
spec: {lang, name (chat title), msgs:[{t,side,text,typing?,vn?:voicefile}], ev:[[t,kind,arg?]], voice:[[t,file,'vn'|'door'|'clear']]; hook:[] = no title card (cold open on a bubble at t=0),
 hook:[l1,l2], cta:"Would you open the door?", end:[l1,l2], follow:"Follow for Message #3", glitch:t, total:t, ticks_until:t,
 quiet:[[a,b]], out}"""
import json, sys, subprocess, wave, os
import numpy as np
sys.path.insert(0, '/home/user/draw')
from chat import render, font, W, H, SR, SND, tone

S = json.load(open(sys.argv[1])); D = os.path.dirname(os.path.abspath(sys.argv[1]))
rng = np.random.default_rng(abs(hash(S['out'])) % 10000)
def box(x, L):
    L = max(1, int(L)); c = np.cumsum(np.concatenate([np.zeros(L), x])); return (c[L:] - c[:-L]) / L
def lp(x, a): return box(box(x, 1 / a), 1 / a)
def env(n, att, dec):
    t = np.arange(n) / SR; return np.minimum(1, t / max(att, 1e-4)) * np.exp(-t * dec)
def knock():
    n = int(0.25 * SR); t = np.arange(n) / SR
    return 0.9 * (np.sin(2 * np.pi * 150 * t) * np.exp(-t * 30) + 0.6 * np.sin(2 * np.pi * 310 * t) * np.exp(-t * 45)) + 0.8 * lp(rng.standard_normal(n), 0.25) * np.exp(-t * 80)
def step():
    n = int(0.3 * SR); t = np.arange(n) / SR
    return 0.7 * np.sin(2 * np.pi * 70 * t) * np.exp(-t * 22) + 0.3 * lp(rng.standard_normal(n), 0.08) * np.exp(-t * 30)
def sand_step():
    n = int(0.35 * SR); t = np.arange(n) / SR
    return lp(rng.standard_normal(n), 0.12) * env(n, 0.04, 9) * 0.7
def rattle():
    out = np.zeros(int(1.2 * SR))
    for k in range(9):
        a = int((k * 0.11 + rng.random() * 0.03) * SR); n = int(0.06 * SR); t = np.arange(n) / SR
        out[a:a + n] += (np.sin(2 * np.pi * 2400 * t) + 0.7 * np.sin(2 * np.pi * 3700 * t)) * np.exp(-t * 90) * 0.35 + rng.standard_normal(n) * np.exp(-t * 120) * 0.25
    return out
def creak(L=1.6):
    n = int(L * SR); t = np.arange(n) / SR
    f = 180 + 120 * np.sin(2 * np.pi * 0.7 * t)
    saw = ((np.cumsum(f) / SR) % 1) * 2 - 1
    return lp(saw * (np.sin(2 * np.pi * 23 * t) > -0.2), 0.15) * 0.5 * env(n, 0.1, 0.6)
def riser(L):
    n = int(L * SR); t = np.arange(n) / SR; f = 80 + 600 * (t / L) ** 2
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 + (lp(w := rng.standard_normal(n), 0.05) * (1 - t / L) + lp(w, 0.45) * (t / L)) * 0.6) * (t / L) ** 1.5
def boom():
    n = int(3.0 * SR); t = np.arange(n) / SR; f = 90 * np.exp(-t * 1.2) + 30
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.1) * 1.2 + lp(rng.standard_normal(n), 0.3) * np.exp(-t * 4) * 0.6
def bell():
    return np.concatenate([tone(660, 0.45, 0.45, 5) + tone(1320, 0.45, 0.15, 7), tone(523, 0.9, 0.45, 3) + tone(1046, 0.9, 0.12, 5)])
def scratch(L=1.8):
    n = int(L * SR); t = np.arange(n) / SR
    s = lp(rng.standard_normal(n), 0.35) * (0.5 + 0.5 * np.sin(2 * np.pi * 3.2 * t) ** 2)
    return s * env(n, 0.2, 0.5) * 0.6
def tick():
    n = int(0.03 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * 3000 * t) * np.exp(-t * 300) * 0.12
def gust(L=3.0):
    n = int(L * SR); t = np.arange(n) / SR
    return lp(rng.standard_normal(n), 0.03) * np.sin(np.pi * t / L) * 2.0
def engine(L=4.0):
    n = int(L * SR); t = np.arange(n) / SR
    return (0.25 * np.sin(2 * np.pi * 42 * t) + 0.15 * np.sin(2 * np.pi * 84 * t)) * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t)) * env(n, 0.3, 0.2)
def heart(): return SND['heart']()
def sting(): return SND['sting']()
def buzz(): return SND['buzz']()
KIND = dict(knock=lambda a: knock(), step=lambda a: step(), sand=lambda a: sand_step(), rattle=lambda a: rattle(), creak=lambda a: creak(),
            riser=lambda a: riser(a or 4.0), boom=lambda a: boom() * 0.5, bell=lambda a: bell(), scratch=lambda a: scratch(),
            heart=lambda a: heart() * 0.8, sting=lambda a: sting(), buzz=lambda a: buzz(), gust=lambda a: gust(), engine=lambda a: engine(),
            ding=lambda a: SND['ding']())
def load(p, g=1.0):
    with wave.open(p) as wf:
        x = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(float) / 32768
    return x * g / max(1e-6, np.abs(x).max()) * 0.8
def prep_voice(src, mode):
    out = os.path.join(D, os.path.basename(src) + f'.{mode}.wav')
    af = {'door': 'highpass=f=200,lowpass=f=900,aecho=0.8:0.6:40:0.35,volume=1.6',
          'clear': 'highpass=f=80,volume=1.5'}.get(mode, 'highpass=f=250,lowpass=f=3800,volume=1.2')   # clear = narrator (Grandma's Rule first line, Dec 20)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(D, src), '-ac', '1', '-ar', str(SR), '-af', af, out], check=True)
    return load(out, 0.9 if mode == 'door' else 1.0)

TOTAL = S['total']; G = S['glitch']
voices = []; msgs = []
for m in S['msgs']:
    m = dict(m)
    if m.get('vn'):
        arr = prep_voice(m['vn'], 'vn'); voices.append((m['t'] + 0.6, arr)); m['vn'] = len(arr) / SR; m['text'] = ''
    msgs.append(m)
for (t, f, mode) in S.get('voice', []):
    voices.append((t, prep_voice(f, mode)))
def bed(n):
    t = np.arange(n) / SR
    a = lp(rng.standard_normal(n), 0.02) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t) ** 2) * 1.4
    a += 0.05 * np.sin(2 * np.pi * 50 * t) + 0.03 * np.sin(2 * np.pi * 100 * t)
    a += (0.10 * np.sin(2 * np.pi * 49 * t) + 0.07 * np.sin(2 * np.pi * 51.5 * t) + 0.05 * np.sin(2 * np.pi * 146.8 * t)) * np.clip(t / 50, 0.3, 1)
    ra = np.ones(n); i0 = int(G * SR); ra[i0:] = np.exp(-(t[i0:] - G) * 0.8)
    for (s0, s1) in S.get('quiet', []): ra[int(s0 * SR):int(s1 * SR)] *= 0.15
    a *= ra
    for k in range(4, int(S.get('ticks_until', 0))):
        s = tick(); i = int(k * SR); a[i:i + len(s)] += s
    for e in S['ev']:
        if e[1] == 'sting' and abs(e[0] - G) < 0.3: continue   # the glitch has its own boom and sting (two lines down): a second sting on the same moment doubled it, and since the mix is scaled by its peak, everything else came out about 3 dB quieter (the four stories of Dec 23)
        s = KIND[e[1]](e[2] if len(e) > 2 else None); i = int(e[0] * SR); a[i:i + len(s)] += s[:max(0, n - i)]
    s = boom() * 0.5; i = int(G * SR); a[i:i + len(s)] += s[:max(0, n - i)]
    s = sting(); a[i:i + len(s)] += s[:max(0, n - i)]
    return a
L = S['lang']; rtl = L == 'ar'
FB = 'Tajawal-ExtraBold.ttf' if rtl else 'Poppins-Black.ttf'
fH = font(FB, 66 if rtl else 58); fC = font(FB, 60 if rtl else 52); fE = font(FB, 84 if rtl else 70); fF = font(FB, 54 if rtl else 46)
CX = 500   # centre of the safe box x 60-940
def fit(d, txt, f, maxw=800):   # phone safe box x 60-940 (Dec 19): shrink until the text fits
    while d.textlength(txt, font=f) > maxw and f.size > 28: f = font(FB, f.size - 4)
    return f
def pill(d, txt, f, y, fill, col=(255, 255, 255)):
    f = fit(d, txt, f); w = d.textlength(txt, font=f)
    d.rounded_rectangle((CX - w / 2 - 34, y, CX + w / 2 + 34, y + f.size + 54), 30, fill=fill)
    d.text((CX - w / 2, y + 22), txt, font=f, fill=col)
def hook(d, im, t):
    for i, txt in enumerate(S['hook']): pill(d, txt, fH, 1050 + i * 135, (150, 20, 20))   # ends by y 1440
def cta(d, im, t):   # call to act from the first second
    pill(d, S['cta'], fC, 250, (255, 214, 0), (20, 20, 20))
def end(d, im, t):   # Dec 23: the end card keeps moving (the question twitches, the follow pill bobs), so the last seconds are never a frozen picture
    k = int(t * 30); dx = int(np.random.default_rng(k // 2).integers(-8, 9)) if k % 11 < 3 else 0
    for i, txt in enumerate(S['end']):
        f = fit(d, txt, fE, 860); w = d.textlength(txt, font=f); y = 760 + i * 130
        if dx and i: d.text((CX - w / 2 - dx, y + 3), txt, font=f, fill=(60, 200, 215))   # cold ghost behind the red line
        d.text((CX - w / 2 + (dx if i else 0), y), txt, font=f, fill=(255, 255, 255) if i == 0 else (230, 60, 60))
    if t >= TOTAL - 3.0: pill(d, S['follow'], fF, 1120 + int(round(7 * np.sin(t * 7))), (255, 214, 0), (20, 20, 20))
def status(t):
    for m in msgs:
        if m['side'] == 'them' and m.get('typing') and m['t'] - m['typing'] <= t < m['t']:
            if rtl: return 'يسجل مقطع صوتي...' if m.get('vn') else 'يكتب...'
            return 'recording audio...' if m.get('vn') else 'typing...'
    return 'متصل الآن' if rtl else 'online'
theme = dict(font='Tajawal-Bold.ttf' if rtl else 'Poppins-Bold.ttf', font_b=FB, msize=62 if rtl else 52,
             bg=(11, 20, 26), bar=(32, 44, 51), avatar=(90, 100, 110), name=(235, 235, 235), status=(140, 160, 170),
             me=(0, 92, 75), them=(32, 44, 51), text_me=(235, 245, 240), text_them=(235, 235, 235), dots=(170, 180, 185), field=(42, 57, 66))
tmp = S['out'] + '.raw.mp4'
render(tmp, S['name'], status, msgs, theme, [(0, 3.4, hook), (0, 3.4, cta)], total=TOTAL, bed=bed, voice=voices, rtl=rtl,
       glitch_at=G, end_card=(G + 1.5, end))
# loudness (Dec 23). The level is set from the story's BODY (the start up to 2 s before the glitch), so the bubbles, the
# steps and the voice sit at the same level in every story and the riser still climbs into the scare. Two earlier tries
# and why they went: a fixed +10 dB left quiet stories near -18 LUFS; measuring the WHOLE mix let the scare decide the
# gain, and the limiter then pressed the build-up flat (body, riser and scare all at one level).
# The limiter's ceiling starts at -2.9 dB, because the AAC encode adds about 2 dB of true peak to a limited mix (the
# first daily run's videos came out at +0.1 to +0.9 dB). The finished file is measured, and the ceiling or the gain is
# corrected until it reads -16.8 to -13 LUFS with its true peak under -0.5 dB.
import re
def _meas(path, af=''):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-vn', '-af', af + 'loudnorm=print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    v = {k: float(x) for k, x in re.findall(r'"(input_i|input_tp)"\s*:\s*"(-?[\d.]+)"', r)}
    return v.get('input_i'), v.get('input_tp')
_body, _ = _meas(tmp, f'atrim=end={max(4.0, G - 2.0):.2f},')
GAIN = max(0.0, min(26.0, -16.0 - _body)) if _body is not None else 10.0
LIM = 0.72
for _try in range(4):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-c:v', 'copy', '-af', f'volume={GAIN:.1f}dB,alimiter=limit={LIM}:attack=3:release=80:level=false',
                    '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', S['out']], check=True)
    _i, _tp = _meas(S['out']); _used = (GAIN, LIM)
    if _i is None or _tp is None or _try == 3: break
    if _tp > -0.5: LIM = round(LIM * 0.92, 3)
    elif _i < -16.8: GAIN += min(3.0, -16.2 - _i)
    elif _i > -13.0: GAIN -= _i + 14.0
    else: break
print(f'sound: body {_body} LUFS, gain {_used[0]:.1f} dB, ceiling {_used[1]}, finished {_i} LUFS, true peak {_tp} dB')
os.remove(tmp)
r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size', '-of', 'csv=p=0', S['out']], capture_output=True, text=True)
print('OK', S['out'], r.stdout.strip())
