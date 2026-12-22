import wave
import numpy as np
from chat import render, font, W, H, SR, SND, tone

def load(p, g=1.0):
    with wave.open(p) as wf:
        return np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(float) / 32768 * g

rng = np.random.default_rng(5)
def box(x, L):
    L = max(1, int(L)); c = np.cumsum(np.concatenate([np.zeros(L), x]))
    return (c[L:] - c[:-L]) / L
def lp(x, a):  # smoothing lowpass (two box passes); a scalar or per-sample array (blended)
    if np.ndim(a) == 0: return box(box(x, 1 / a), 1 / a) * 1.0
    lo, hi = box(box(x, 20), 20), box(box(x, 2), 2)
    w = (np.asarray(a) - 0.05) / 0.4
    return lo * (1 - w) + hi * w
def env(n, att, dec):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(att, 1e-4)) * np.exp(-t * dec)
def knock():
    n = int(0.25 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 150 * t) * np.exp(-t * 30) + 0.6 * np.sin(2 * np.pi * 310 * t) * np.exp(-t * 45)
    click = lp(rng.standard_normal(n), 0.25) * np.exp(-t * 80)
    return 0.9 * body + 0.8 * click
def step():
    n = int(0.3 * SR); t = np.arange(n) / SR
    return 0.7 * np.sin(2 * np.pi * 70 * t) * np.exp(-t * 22) + 0.3 * lp(rng.standard_normal(n), 0.08) * np.exp(-t * 30)
def rattle():
    out = np.zeros(int(1.2 * SR))
    for k in range(9):
        a = int((k * 0.11 + rng.random() * 0.03) * SR); n = int(0.06 * SR); t = np.arange(n) / SR
        c = (np.sin(2 * np.pi * 2400 * t) + 0.7 * np.sin(2 * np.pi * 3700 * t)) * np.exp(-t * 90) * 0.35 + rng.standard_normal(n) * np.exp(-t * 120) * 0.25
        out[a:a + n] += c
    return out
def creak(L=1.6):
    n = int(L * SR); t = np.arange(n) / SR
    f = 180 + 120 * np.sin(2 * np.pi * 0.7 * t) + 30 * rng.standard_normal(n).cumsum() / np.sqrt(n) * 8
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = (ph / (2 * np.pi)) % 1 * 2 - 1
    gate = (np.sin(2 * np.pi * 23 * t) > -0.2).astype(float)
    return lp(saw * gate, 0.15) * 0.5 * env(n, 0.1, 0.6)
def riser(L):
    n = int(L * SR); t = np.arange(n) / SR
    f = 80 + 600 * (t / L) ** 2
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 + lp(rng.standard_normal(n), 0.05 + 0.4 * t / L) * 0.6
    return s * (t / L) ** 1.5
def boom():
    n = int(3.0 * SR); t = np.arange(n) / SR
    f = 90 * np.exp(-t * 1.2) + 30
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.1) * 1.2 + lp(rng.standard_normal(n), 0.3) * np.exp(-t * 4) * 0.6
def tick():
    n = int(0.03 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 3000 * t) * np.exp(-t * 300) * 0.12

TOTAL = 62.0
EV = []  # (t, array)
for k in range(5): EV.append((21.8 + k * 0.72, step() * (0.4 + k * 0.12)))
for k, dt in enumerate([0, 0.32, 0.64]): EV.append((26.4 + dt, knock()))
EV.append((27.9, load('door.wav', 2.6)))
for k, dt in enumerate([0, 0.3, 0.6]): EV.append((38.0 + dt, knock() * 0.8))
for k in range(4): EV.append((44.0 + k * 0.6, SND['heart']() * 0.8))
EV.append((51.6, rattle()))
EV.append((52.2, riser(4.4)))
for k in range(6): EV.append((52.4 + k * 0.5, SND['heart']() * (0.7 + k * 0.08)))
EV.append((56.1, creak()))
EV.append((56.9, boom() * 0.5)); EV.append((56.9, SND['sting']()))

def bed(n):
    t = np.arange(n) / SR
    wind = lp(rng.standard_normal(n), 0.02) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t) ** 2) * 1.4
    hum = 0.05 * np.sin(2 * np.pi * 50 * t) + 0.03 * np.sin(2 * np.pi * 100 * t)
    drone = (0.10 * np.sin(2 * np.pi * 49 * t) + 0.07 * np.sin(2 * np.pi * 51.5 * t) + 0.05 * np.sin(2 * np.pi * 146.8 * t)) * np.clip(t / 50, 0.3, 1)
    a = wind + hum + drone
    ra = np.ones(n); ra[int(56.9 * SR):] = np.exp(-(t[int(56.9 * SR):] - 56.9) * 0.8)
    # silence the bed briefly right after the door voice and right before the creak
    for (s0, s1) in [(31.7, 32.6), (55.2, 56.1)]:
        ra[int(s0 * SR):int(s1 * SR)] *= 0.15
    a *= ra
    for k in range(int(51.6)):
        if k > 3: s = tick(); i = int(k * SR); a[i:i + len(s)] += s
    for (t0, s) in EV:
        i = int(t0 * SR); a[i:i + len(s)] += s[:max(0, n - i)]
    return a

dad = load('dad_note.wav', 2.2)
msgs = [
    dict(t=1.2, side='them', text='وينك؟', typing=0.8),
    dict(t=2.9, side='me', text='في غرفتي، ليش؟'),
    dict(t=5.0, side='them', text='أبوك معك في البيت؟', typing=1.0),
    dict(t=7.6, side='me', text='إيه، في المطبخ يسوي شاي. قبل شوي نادى علي'),
    dict(t=11.8, side='them', text='أنا وأبوك في السيارة من ساعة. راجعين من العزيمة', typing=2.4),
    dict(t=14.2, side='me', text='؟؟؟'),
    dict(t=15.6, side='me', text='طيب مين اللي في المطبخ'),
    dict(t=18.8, side='them', text='لا تطلع من غرفتك. قفل الباب الحين', typing=2.2),
    dict(t=20.6, side='me', text='قفلته'),
    dict(t=25.2, side='me', text='أحد يمشي في الممر'),
    dict(t=32.4, side='me', text='يطق الباب... ويقول: الشاي جاهز يا ولدي'),
    dict(t=35.4, side='them', text='لا ترد عليه', typing=1.4),
    dict(t=37.0, side='me', text='صوته نفس صوت أبوي بالضبط'),
    dict(t=41.0, side='them', text='', vn=len(dad) / SR, typing=1.8),
    dict(t=49.0, side='me', text='يمه... اللي ورا الباب قال نفس الكلام'),
    dict(t=51.0, side='them', text='شغلت كاميرا البيت من جوالي', typing=1.2),
    dict(t=54.2, side='them', text='ليش فتحت باب غرفتك؟', typing=1.6),
    dict(t=55.8, side='me', text='ما فتحته...'),
]
def status(t):
    for m in msgs:
        if m['side'] == 'them' and m.get('typing') and m['t'] - m['typing'] <= t < m['t']:
            return 'يسجل مقطع صوتي...' if m.get('vn') else 'يكتب...'
    return 'متصل الآن'
fH = font('Tajawal-ExtraBold.ttf', 66); fE = font('Tajawal-ExtraBold.ttf', 84)
def hook(d, im, t):
    for i, txt in enumerate(['رسالة من أمي', 'الساعة 2:47 الفجر']):
        w = d.textlength(txt, font=fH)
        d.rounded_rectangle(((W - w) / 2 - 34, 1380 + i * 130, (W + w) / 2 + 34, 1500 + i * 130), 30, fill=(150, 20, 20))
        d.text(((W - w) / 2, 1398 + i * 130), txt, font=fH, fill=(255, 255, 255))
def end(d, im, t):
    for i, txt in enumerate(['تبي الجزء الثاني؟', 'اكتب 1 في التعليقات']):
        w = d.textlength(txt, font=fE)
        d.text(((W - w) / 2, 820 + i * 130), txt, font=fE, fill=(255, 255, 255) if i == 0 else (230, 60, 60))
theme = dict(font='Tajawal-Bold.ttf', font_b='Tajawal-ExtraBold.ttf', msize=62,
             bg=(11, 20, 26), bar=(32, 44, 51), avatar=(90, 100, 110), name=(235, 235, 235), status=(140, 160, 170),
             me=(0, 92, 75), them=(32, 44, 51), text_me=(235, 245, 240), text_them=(235, 235, 235), dots=(170, 180, 185),
             field=(42, 57, 66))
render('/home/user/draw/pilot_dark_chat_ar_v2.mp4', 'أمي', status, msgs, theme,
       [(0, 3.4, hook)], total=TOTAL, bed=bed, voice=[(41.6, dad)], rtl=True, glitch_at=56.9, end_card=(58.4, end))
print('ok')
