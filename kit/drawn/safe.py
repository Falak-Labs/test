# Shared helpers for the Build-It drawn styles of HUB NOTE J (bridge test, blueprint quiz, size comparison).
# Frames 1080x1920 drawn with PIL, piped to ffmpeg. Text is placed only inside the phone safe zone:
#   everything inside x 86-918, y 288-1440, and nothing right of x 760 below y 860 (TikTok/Reels buttons).
import math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, SR = 1080, 1920, 30, 44100
KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = os.path.join(KIT, 'fonts')
SAFE_L, SAFE_R, SAFE_R_LOW, SAFE_T, SAFE_B, LOW_Y = 96, 908, 750, 288, 1440, 860
_fc = {}
FONTS = {'en': ('Poppins-Black.ttf', 'Poppins-Bold.ttf'), 'ar': ('ar/Tajawal-Black.ttf', 'ar/Tajawal-ExtraBold.ttf')}
def F(n, s):
    k = (n, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(os.path.join(FD, n), s)
    return _fc[k]
class Txt:
    """Writes text centred inside the safe zone, shrinking the font until it fits."""
    def __init__(s, lang): s.lang = lang; s.big, s.small = FONTS[lang]
    def __call__(s, d, y, txt, size, fill, stroke=6, bold=True, sfill=(0, 0, 0), x=None, maxw=None):
        name = s.big if bold else s.small
        if s.lang == 'ar': size = int(size * 1.08)
        f = F(name, size)
        low = y + size * 1.25 > LOW_Y
        l, r = SAFE_L, (SAFE_R_LOW if low else SAFE_R)
        lim = (r - l - 2 * stroke) if maxw is None else min(maxw, r - l - 2 * stroke)
        while d.textlength(txt, font=f) > lim and size > 18: size -= 3; f = F(name, size)
        w = d.textlength(txt, font=f)
        cx = (l + r) / 2 if x is None else x
        x0 = min(max(cx - w / 2, l + stroke), r - stroke - w)
        yy = y - (size * 0.12 if s.lang == 'ar' else 0)
        d.text((x0, yy), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=sfill)
        return size
def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def mix(c1, c2, t): return tuple(int(lerp(a, b, max(0, min(1, t)))) for a, b in zip(c1, c2))
class Audio:
    def __init__(s, dur): s.a = np.zeros(int(dur * SR) + SR, np.float32)
    def put(s, t, x, g=1.0):
        i = int(t * SR); x = x[:max(0, len(s.a) - i)]; s.a[i:i + len(x)] += g * x
    def save(s, path):
        a = s.a / max(1e-6, np.abs(s.a).max()) * 0.89
        raw = path + '.raw.wav'
        with wave.open(raw, 'wb') as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
            wf.writeframes((a * 32767).astype(np.int16).tobytes())
        # one-pass loudnorm lands ~2 dB under target on these sounds (kit/drawn/README notes): -12 gives about -14 LUFS
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', 'loudnorm=I=-12:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false',
                        '-ar', str(SR), path], check=True)
        os.remove(raw)
def tt(L): return np.arange(int(L * SR)) / SR
def tone(f, L, amp=0.4, dec=6.0, harm=(1, .5, .25)):
    t = tt(L); y = sum(h * np.sin(2 * np.pi * f * (k + 1) * t) for k, h in enumerate(harm))
    return (amp * y * np.exp(-dec * t)).astype(np.float32)
def noise(L, amp=0.3, dec=8.0, smooth=1):
    y = np.random.randn(int(L * SR)).astype(np.float32)
    if smooth > 1: y = np.convolve(y, np.ones(smooth) / smooth, 'same') * math.sqrt(smooth)
    return (amp * y * np.exp(-dec * tt(L))).astype(np.float32)
def boom(L=1.2, amp=0.9):
    t = tt(L); f = 90 * np.exp(-2.5 * t) + 35
    return (amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-3 * t) + noise(L, 0.35, 5, 30)).astype(np.float32)
def thud(amp=0.6):
    t = tt(0.3); f = 110 * np.exp(-18 * t) + 40
    return (amp * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-14 * t)).astype(np.float32)
def whoosh(L=0.8, amp=0.4):
    y = noise(L, 1.0, 0, 8); env = np.sin(np.pi * tt(L) / L) ** 2
    return (amp * y * env).astype(np.float32)
def ding(amp=0.4): return tone(1318.5, 1.2, amp, 4, (1, .3, .15)) + np.pad(tone(1975.5, 1.0, amp * .5, 5), (0, int(.2 * SR)))
def tick(amp=0.35): return tone(2000, 0.05, amp, 60, (1,))
def creak(L=0.7, amp=0.2):
    t = tt(L); f = 180 + 60 * np.sin(2 * np.pi * 3 * t) + 40 * t
    return (amp * np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * t / L) * (0.5 + 0.5 * np.random.rand(len(t)))).astype(np.float32)
def bed(a, dur, bpm=112, root=45, amp=0.12, chords=((0, 3, 7), (-4, 0, 3), (-2, 2, 5), (-5, -1, 2))):
    beat = 60 / bpm; n = int(dur / beat)
    for i in range(n):
        ch = chords[(i // 8) % len(chords)]
        hz = 440 * 2 ** ((root + ch[i % 3] + 12 - 69) / 12)
        a.put(i * beat, tone(hz, beat * 1.6, amp, 5, (1, .4, .2)))
        if i % 2 == 0: a.put(i * beat, tone(440 * 2 ** ((root + ch[0] - 69) / 12), beat * 2, amp * 1.4, 3, (1, .6)))
        if i % 4 == 0: a.put(i * beat, (np.sin(2 * np.pi * np.cumsum(120 * np.exp(-25 * tt(.25)) + 45) / SR) * np.exp(-12 * tt(.25)) * amp * 3).astype(np.float32))
        if i % 2 == 1: a.put(i * beat, noise(0.06, amp * 0.8, 50))
def writer(path, wav):
    return subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
        '-shortest', '-movflags', '+faststart', path], stdin=subprocess.PIPE)
def safe_overlay(path_in, path_out):
    """Draws the safe-zone lines on a still, for checking."""
    im = Image.open(path_in).convert('RGB'); d = ImageDraw.Draw(im)
    d.rectangle([86, 288, 918, 1440], outline=(255, 0, 255), width=4)
    d.rectangle([760, 860, 918, 1440], outline=(255, 0, 0), width=4)
    im.save(path_out)
