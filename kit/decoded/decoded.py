# "Decoded" cartoon explainer engine for Build-It (EN @congratsengineer, AR @kef.tenbeni).
# Ahmad picked this style on Dec 19 2026 ("Yes I like it"): a bright cel-shaded workshop, one everyday object shown
# step by step as it is made, calm narrator, word-by-word captions, chunky labels, a surprise fact. Reference:
# TikTok @theworlddcd. Everything is DRAWN here (PIL, 2x supersampled); no generated pictures or video.
#
#   python3 decoded.py builds/<slug>/<slug>.py en|ar             -> /home/user/draw/<slug>-<lang>.mp4 (a Short)
#   python3 decoded.py builds/<slug>/<slug>.py en|ar --story     -> <slug>-<lang>-story.mp4 (no follow ending, for longs)
#   python3 decoded.py builds/<slug>/<slug>.py en|ar 0.5 12 30   -> stills <slug>-<lang>-<t>.png to check
#
# A build file sits in builds/<slug>/ next to <slug>-<lang>.mp3 and <slug>-<lang>.words.json ([[word, start, end], ...],
# the word times the ElevenLabs MCP returns). It defines, and may use every helper below:
#   ANCHORS = {'en': [...], 'ar': [...]}  first word of each scene (searched in order after the previous anchor, startswith),
#             or its word index (int) when a word repeats inside the scene before
#   EVENTS  = {'en': {name: word}, 'ar': {...}}  -> EVT[name] = start time of that word (after the first scene)
#   MERGE   = {'ar': [(first_word, n_words, 'shown')]}  caption tokens to merge (numbers said as words, "آي بي إم")
#   LABELS  = {'en': {...}, 'ar': {...}}  -> L[key]
#   SCENES  = [fn, ...] one per anchor; fn(t, u, D) draws scene at local time u (s) of a scene D long; the LAST is the
#             follow ending (dropped with --story). MATI = table-mat colour index per scene (0-3).
#   sfx(a)  optional: extra sounds on the Audio a (pops, thuds...). Whoosh on cuts, music bed and voice are automatic.
#   AUTO_FOLLOW = True  (NEW ENDING, Dec 23 2026; the growth playbook asks for it): the build has NO follow scene and the
#             script has NO spoken follow sentence. The last scene is the payoff and keeps moving; a small FOLLOW banner slides
#             in over the last FOLLOW_SECS (3.0) seconds, inside the phone safe box, and the video ends TAIL (0.5 s) after the
#             last word. NEXT = {'en': 'PART 11 NEXT', 'ar': '...'} adds a line to the banner. Studio measured why: viewers
#             swiped away from the 4-5 s static FOLLOW card, and YouTube picked that card as the thumbnail.
# SCREEN RULE: drawn coordinates are 1080x1920 BEFORE the camera; the camera zooms ~1.16-1.33 around (470, 1010), so put
# labels at y 680-880 (they land under the captions), the hero object in x 120-780, y 860-1520. Captions sit at y 340.
# A label ABOVE the captions (when the object fills the picture): slabel(t, txt, k, col). It is pinned to the finished
# picture between the top of the phone safe area (y 220) and the captions. Never put a label() above y 680: it rides the
# camera out of the safe area (the builds of Dec 24-25 2026 did, LAB_Y = 420; Arabic stood half above the line).
# LABEL CHECK: every label() and slabel() of a render is measured on the finished picture. A label whose ink leaves the
# safe area (x 60-940, y 220-1440) is printed after the render and written to <video>.mp4.safe.txt, and the verdict goes
# into the video itself (mp4 comment "labels=OK" or "labels=FAIL"). The gate (kit/gate/gate.py) fails the video on it.
# PLACE NOTE (Dec 26 2026): the same comment says whether the build drew its own background ("bg=own": it defines
# make_bg(kind), as builds/flush and builds/tap do) or stands in the workshop ("bg=workshop"). The gate fails a "What if"
# that stands in the workshop: a "What if" opens in the place of its question (playbook/build-it.md).
import sys, math, random, os, subprocess, json, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'drawn'))
from safe import Audio, tt, tone, noise, whoosh, thud, ding, lerp, ease, mix

W, H, FPS, SR = 1080, 1920, 30, 44100
S = 2
FD = os.path.join(os.path.dirname(HERE), 'fonts') + '/'
OUT = (44, 34, 52)
_fc = {}
def F(n, s):
    k = (n, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + n, s)
    return _fc[k]

BUILD = sys.argv[1]; LANG = sys.argv[2]
STORY = '--story' in sys.argv
STILLS = [a for a in sys.argv[3:] if a != '--story']
BDIR = os.path.dirname(os.path.abspath(BUILD)); SLUG = os.path.basename(BDIR)
# Voice pace (Ahmad, Dec 20 2026: "make it speak a lil faster"): the mp3 is sped up by VOICE_SPEED with ffmpeg atempo
# (pitch kept) and every word time is divided by it. 1.12 is the FLOOR: the environment may ask for a faster pace, never
# for a slower one (on Dec 25 2026 a run rendered at 1.0 to reach the gate's length). A video that comes out too short
# needs more words in its script and a new voice take, not a slower voice.
PACE_FLOOR = 1.12
VOICE_SPEED = max(PACE_FLOOR, float(os.environ.get('VOICE_SPEED', PACE_FLOOR)))
if 'VOICE_SPEED' in os.environ and float(os.environ['VOICE_SPEED']) < PACE_FLOOR:
    print(f"VOICE_SPEED={os.environ['VOICE_SPEED']} is ignored: the voice never runs slower than {PACE_FLOOR} (Ahmad's rule)")
_w = json.load(open(os.path.join(BDIR, f'{SLUG}-{LANG}.words.json')))
_w = [[x[0], x[1] / VOICE_SPEED, x[2] / VOICE_SPEED] for x in _w]
WORDS = [x[0] for x in _w]; ST = [x[1] for x in _w]; END = _w[-1][2]
def find(w, after=0):
    for i in range(after, len(WORDS)):
        if WORDS[i].startswith(w): return i
    raise KeyError(w)
BIG = 'Poppins-Black.ttf' if LANG == 'en' else 'ar/Tajawal-Black.ttf'
REG = 'Poppins-SemiBold.ttf' if LANG == 'en' else 'ar/Tajawal-Bold.ttf'
HANDLE = '@congratsengineer' if LANG == 'en' else '@kef.tenbeni'
# ---------------------------------------------------------------- toon drawing (coords in 1x, drawn at S)
def sc(v): return [x * S for x in v]
def dk(c, f=0.72): return tuple(int(x * f) for x in c[:3])
def lt(c, f=0.35): return tuple(int(x + (255 - x) * f) for x in c[:3])
class T:
    def __init__(s, img): s.img = img; s.d = ImageDraw.Draw(img, 'RGBA')
    def ell(s, cx, cy, rx, ry, fill, w=5, shade=True):
        d = s.d
        if shade:
            d.ellipse(sc([cx - rx, cy - ry, cx + rx, cy + ry]), fill=dk(fill))
            k = 0.14
            d.ellipse(sc([cx - rx, cy - ry, cx + rx - 2 * rx * k, cy + ry - 2 * ry * k]), fill=fill)
            d.ellipse(sc([cx - rx * .55, cy - ry * .7, cx - rx * .15, cy - ry * .35]), fill=lt(fill, .45) + (140,))
        else: d.ellipse(sc([cx - rx, cy - ry, cx + rx, cy + ry]), fill=fill)
        if w: d.ellipse(sc([cx - rx, cy - ry, cx + rx, cy + ry]), outline=OUT, width=w * S)
    def rr(s, x0, y0, x1, y1, r, fill, w=5, shade=True):
        d = s.d
        if shade:
            d.rounded_rectangle(sc([x0, y0, x1, y1]), r * S, fill=dk(fill))
            d.rounded_rectangle(sc([x0, y0, x1 - (x1 - x0) * .1, y1 - (y1 - y0) * .1]), r * S, fill=fill)
        else: d.rounded_rectangle(sc([x0, y0, x1, y1]), r * S, fill=fill)
        if w: d.rounded_rectangle(sc([x0, y0, x1, y1]), r * S, outline=OUT, width=w * S)
    def poly(s, pts, fill, w=5):
        p = [(x * S, y * S) for x, y in pts]
        s.d.polygon(p, fill=fill)
        if w: s.d.line(p + [p[0]], fill=OUT, width=w * S, joint='curve')
    def line(s, pts, col, w):
        s.d.line([(x * S, y * S) for x, y in pts], fill=col, width=int(w * S), joint='curve')
    def thick(s, pts, col, w):   # outlined stroke (arms, hoses)
        s.line(pts, OUT, w + 10)
        for x, y in (pts[0], pts[-1]): s.d.ellipse(sc([x - (w + 10) / 2, y - (w + 10) / 2, x + (w + 10) / 2, y + (w + 10) / 2]), fill=OUT)
        s.line(pts, col, w)
        for x, y in (pts[0], pts[-1]): s.d.ellipse(sc([x - w / 2, y - w / 2, x + w / 2, y + w / 2]), fill=col)
    def text(s, cx, cy, txt, size, fill, stroke=8, font=None, rot=0):
        f = F(font or BIG, size * S)
        tw = s.d.textlength(txt, font=f)
        if rot == 0:
            s.d.text((cx * S - tw / 2, cy * S - size * S * .62), txt, font=f, fill=fill, stroke_width=stroke * S, stroke_fill=OUT)
        else:
            im = Image.new('RGBA', (int(tw + 40 * S), int(size * S * 1.8)), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((20 * S, size * S * .15), txt, font=f, fill=fill, stroke_width=stroke * S, stroke_fill=OUT)
            im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
            s.img.alpha_composite(im, (int(cx * S - im.width / 2), int(cy * S - im.height / 2)))

def person(t: T, cx, by, s=1.0, shirt=(240, 150, 60), hair=(70, 40, 30), skin=(236, 180, 140), pants=(50, 60, 110), armL=None, armR=None, smile=1, glasses=False):
    # simple cartoon worker; armL/armR = hand positions (absolute) or None
    hw = 70 * s
    t.rr(cx - 50 * s, by - 170 * s, cx - 8 * s, by, 12 * s, pants, 4)
    t.rr(cx + 8 * s, by - 170 * s, cx + 50 * s, by, 12 * s, pants, 4)
    t.rr(cx - 60 * s, by - 8 * s, cx - 2 * s, by + 14 * s, 8 * s, (60, 40, 35), 3, False)
    t.rr(cx + 2 * s, by - 8 * s, cx + 60 * s, by + 14 * s, 8 * s, (60, 40, 35), 3, False)
    sh = (cx - hw, by - 380 * s); sR = (cx + hw, by - 380 * s)
    hL = armL or (cx - hw - 20 * s, by - 190 * s); hR = armR or (cx + hw + 20 * s, by - 190 * s)
    t.thick([(sh[0] + 10 * s, sh[1] + 30 * s), ((sh[0] + hL[0]) / 2 - 15 * s, (sh[1] + hL[1]) / 2 + 20 * s), hL], shirt, 34 * s)
    t.thick([(sR[0] - 10 * s, sR[1] + 30 * s), ((sR[0] + hR[0]) / 2 + 15 * s, (sR[1] + hR[1]) / 2 + 20 * s), hR], shirt, 34 * s)
    t.rr(cx - hw, by - 390 * s, cx + hw, by - 150 * s, 40 * s, shirt, 5)
    t.ell(hL[0], hL[1], 20 * s, 20 * s, skin, 4, False); t.ell(hR[0], hR[1], 20 * s, 20 * s, skin, 4, False)
    t.rr(cx - 20 * s, by - 420 * s, cx + 20 * s, by - 385 * s, 6 * s, skin, 4, False)
    hx, hy = cx, by - 480 * s
    t.ell(hx, hy, 62 * s, 70 * s, skin, 5)
    t.d.chord(sc([hx - 66 * s, hy - 80 * s, hx + 66 * s, hy + 30 * s]), 180, 360, fill=hair, outline=OUT, width=5 * S)
    for ex in (-22, 22):
        t.d.ellipse(sc([hx + ex * s - 7 * s, hy + 5 * s, hx + ex * s + 7 * s, hy + 21 * s]), fill=OUT)
        if glasses: t.d.ellipse(sc([hx + ex * s - 19 * s, hy - 4 * s, hx + ex * s + 19 * s, hy + 30 * s]), outline=OUT, width=4 * S)
    if smile > 0: t.d.arc(sc([hx - 24 * s, hy + 20 * s, hx + 24 * s, hy + 52 * s]), 15, 165, fill=OUT, width=5 * S)
    else: t.d.arc(sc([hx - 22 * s, hy + 40 * s, hx + 22 * s, hy + 64 * s]), 200, 340, fill=OUT, width=5 * S)

def hand(t, fx, fy, sleeve=(70, 150, 220)):
    # pointing hand from the lower right; fingertip at (fx, fy)
    t.thick([(fx + 330, fy + 560), (fx + 120, fy + 200)], sleeve, 110)
    t.ell(fx + 95, fy + 165, 70, 62, (236, 180, 140), 5)
    t.thick([(fx + 60, fy + 120), (fx, fy)], (236, 180, 140), 44)
    t.d.ellipse(sc([fx - 14, fy - 6, fx + 14, fy + 20]), fill=(250, 220, 210), outline=OUT, width=3 * S)
    for k in range(3): t.d.arc(sc([fx + 70 + k * 18, fy + 120 + k * 22, fx + 120 + k * 18, fy + 160 + k * 22]), 200, 330, fill=OUT, width=3 * S)

def burst(t: T, cx, cy, k, col=(255, 230, 80), n=10, r0=30, r1=110):
    if not 0 <= k <= 1: return
    for i in range(n):
        a = i / n * 2 * math.pi + 0.3
        ra = lerp(r0, r1, ease(k)); rb = ra + 40 * (1 - k)
        t.line([(cx + math.cos(a) * ra, cy + math.sin(a) * ra), (cx + math.cos(a) * rb, cy + math.sin(a) * rb)], col + (int(255 * (1 - k)),), 9)

def stamp(t: T, cx, cy, txt, k, col=(230, 50, 60), rot=12):
    if k <= 0: return
    sz = 120 * (1 + 1.4 * (1 - ease(min(1, k * 4))))
    t.text(cx, cy, txt, int(sz), col + (255,), 10, rot=rot)

def label(t: T, cx, cy, txt, k, col=(255, 214, 60), size=96, rot=0):
    if k <= 0: return
    pop = 1 + 0.35 * math.sin(min(1, k * 3) * math.pi) * (1 - min(1, k * 3)) if k < .34 else 1
    t.text(cx, cy, txt, int(size * min(1, k * 5) * pop) + 1, col + (255,), 9, rot=rot)
    if k >= .34 and rot == 0:                       # settled: where does its ink stand on the finished picture?
        f = F(BIG, (int(size) + 1) * S)
        b = t.d.textbbox((cx * S - t.d.textlength(txt, font=f) / 2, cy * S - (int(size) + 1) * S * .62), txt, font=f)
        safe_note(txt, to_screen(b[0] / S, b[1] / S) + to_screen(b[2] / S, b[3] / S))

# ---------------------------------------------------------------- the camera, and text pinned to the finished picture
SAFE = (60, 220, 940, 1440)                 # phone safe area on the finished 1080x1920 picture (Ahmad's screen rule)
TOP_LABEL = (500, 278, 790, 90)             # slabel's place: centre x, centre y, widest ink, tallest ink (finished pixels)
CAMZ = 1.2                                  # the camera's zoom for the frame being drawn; frame() sets it before the scene
NOW_T = 0.0                                 # that frame's time in seconds
SAFE_LOG = None                             # while a video renders: the file the label check writes to
def _cam_y():
    ch_ = H / CAMZ
    return min(H - ch_ / 2, max(ch_ / 2, 1010))
def to_screen(x, y):
    """A drawn point -> where the camera puts it on the finished picture (for the frame being drawn)."""
    return (W / 2 + (x - 470) * CAMZ, H / 2 + (y - _cam_y()) * CAMZ)
def to_drawn(sx, sy):
    """A point of the finished picture -> where to draw it before the camera (for the frame being drawn)."""
    return (470 + (sx - W / 2) / CAMZ, _cam_y() + (sy - H / 2) / CAMZ)
def safe_note(txt, box, slack=4):
    """Remember a label whose ink (left, top, right, bottom on the finished picture) leaves the phone safe area."""
    if SAFE_LOG and (box[0] < SAFE[0] - slack or box[1] < SAFE[1] - slack or box[2] > SAFE[2] + slack or box[3] > SAFE[3] + slack):
        with open(SAFE_LOG, 'a', encoding='utf-8') as f:
            f.write('\t'.join([f'{NOW_T:.2f}', txt] + [f'{v:.0f}' for v in box]) + '\n')
def slabel(t: T, txt, k, col=(255, 214, 60), size=120, at=None):
    """The chunky label ABOVE the captions, pinned to the finished picture: it does not ride the camera, so in every
    frame it stays inside the phone safe area and clear of the captions (y 340 and below).
    size = the wished font size in finished-picture pixels; the text is shrunk until its ink fits the band (Arabic with
    tashkeel is taller than Latin capitals, so it comes out smaller). k = seconds since it appeared / 0.6, as for label().
    at = (centre x, centre y, widest ink, tallest ink) on the finished picture, when the band of TOP_LABEL does not fit."""
    if k <= 0: return
    sx, sy, maxw, maxh = at or TOP_LABEL
    b = t.d.textbbox((0, 0), txt, font=F(BIG, int(size)))                     # ink at the wished size, no outline
    fit = min(1, maxw / max(1, b[2] - b[0]), maxh / max(1, b[3] - b[1]))
    pop = 1 + 0.05 * math.sin(min(1, k * 3) * math.pi) if k < .34 else 1      # a small pop that stays inside the band
    px = size * fit * min(1, k * 5) * pop                                     # font size on the finished picture, this frame
    f = F(BIG, max(2, int(px / CAMZ * S)))                                    # the same before the camera, supersampled
    b = t.d.textbbox((0, 0), txt, font=f)
    dx, dy = to_drawn(sx, sy)
    x0, y0 = dx * S - (b[0] + b[2]) / 2, dy * S - (b[1] + b[3]) / 2           # centred by its real ink box
    t.d.text((x0, y0), txt, font=f, fill=col + (255,), stroke_width=max(2, int(px * 0.08 / CAMZ * S)), stroke_fill=OUT)
    if k >= .34: safe_note(txt, to_screen((x0 + b[0]) / S, (y0 + b[1]) / S) + to_screen((x0 + b[2]) / S, (y0 + b[3]) / S))

# ---------------------------------------------------------------- background (cozy workshop), drawn once per mat colour
MATS = [(38, 150, 140), (112, 74, 176), (60, 78, 176), (214, 92, 72)]
def make_bg(mat):
    img = Image.new('RGBA', (W * S, H * S), (78, 116, 200, 255)); t = T(img); d = t.d
    for y in range(0, 1080, 4): d.rectangle(sc([0, y, W, y + 4]), fill=mix((96, 136, 214), (66, 100, 184), y / 1080))
    # window with tree
    t.rr(40, 150, 430, 640, 10, (250, 245, 230), 6, False)
    d.rectangle(sc([62, 172, 408, 618]), fill=(150, 210, 245))
    t.ell(250, 400, 150, 130, (90, 170, 80), 5); t.ell(170, 330, 90, 80, (110, 190, 90), 5); t.rr(235, 480, 265, 618, 6, (130, 90, 60), 4, False)
    d.rectangle(sc([230, 172, 240, 618]), fill=(250, 245, 230)); d.rectangle(sc([62, 390, 408, 400]), fill=(250, 245, 230))
    d.rounded_rectangle(sc([40, 150, 430, 640]), 10 * S, outline=OUT, width=6 * S)
    # pegboard + tools
    t.rr(560, 140, 1060, 700, 14, (238, 210, 160), 6, False)
    for yy in range(170, 690, 36):
        for xx in range(590, 1050, 36): d.ellipse(sc([xx - 4, yy - 4, xx + 4, yy + 4]), fill=(196, 160, 110))
    t.ell(650, 260, 52, 52, (230, 70, 70), 5); d.ellipse(sc([626, 236, 674, 284]), fill=(238, 210, 160), outline=OUT, width=4 * S)
    t.poly([(760, 220), (900, 360), (760, 360)], (250, 200, 60), 5); d.polygon(sc([778, 290, 840, 340, 778, 340]), fill=(238, 210, 160), outline=OUT, width=3 * S)
    t.rr(950, 200, 980, 420, 10, (150, 155, 170), 5); t.rr(930, 400, 1000, 470, 12, (150, 155, 170), 5)
    t.rr(620, 420, 650, 600, 8, (240, 140, 50), 5); t.rr(605, 590, 665, 640, 8, (90, 90, 100), 5)
    # shelf with jars and plant
    t.rr(-20, 760, 1100, 800, 6, (232, 178, 112), 6)
    for k, (x, c) in enumerate([(470, (220, 70, 60)), (560, (60, 170, 180)), (650, (240, 200, 60)), (740, (80, 160, 90)), (830, (160, 90, 190)), (920, (230, 120, 60))]):
        hh = 110 + 25 * (k % 2)
        t.rr(x - 38, 760 - hh, x + 38, 760, 10, c, 5); t.rr(x - 42, 760 - hh - 22, x + 42, 760 - hh + 6, 6, lt(c, .25), 5)
    t.poly([(110, 760), (250, 760), (235, 640), (125, 640)], (235, 130, 70), 5)
    t.rr(150, 520, 210, 650, 28, (80, 170, 90), 5); t.rr(105, 560, 145, 620, 18, (80, 170, 90), 5); t.rr(215, 540, 255, 610, 18, (80, 170, 90), 5)
    # table and mat
    t.rr(-20, 1060, 1100, 1120, 6, (236, 136, 96), 6)
    d.rectangle(sc([0, 1110, W, H]), fill=mat + (255,))
    gl = lt(mat, .25) + (255,)
    for k in range(12):
        y = 1110 + (k ** 1.6) * 14
        d.line(sc([0, y, W, y]), fill=gl, width=3 * S)
    for k in range(-8, 9):
        d.line(sc([540 + k * 70, 1110, 540 + k * 230, H]), fill=gl, width=3 * S)
    return img
BG = {}

def follow_card(t, u, prop=None):
    """Default follow ending: optional prop(t, u) drawn in the middle, FOLLOW + handle."""
    if prop: prop(t, u)
    label(t, 450, 720, 'FOLLOW' if LANG == 'en' else 'تابعنا', u / 0.6, (255, 214, 60), 140)
    label(t, 450, 880, HANDLE, (u - 0.4) / 0.6, (255, 255, 255), 58)

def follow_banner(im, k):
    """New follow ending: a banner on the finished frame (screen coordinates, left of the platform buttons, inside the
    phone safe box). k = seconds since it appeared. It never stands still (small bob), so the ending is not a static card."""
    if k <= 0: return
    d = ImageDraw.Draw(im, 'RGBA')
    nxt = NEXT.get(LANG) if isinstance(NEXT, dict) else None
    a = ease(min(1, k / 0.35)); bob = 5 * math.sin(k * 5)
    x0, x1 = 80, 750; hgt = 212 if nxt else 158
    y1 = 1418 + (1 - a) * 300 + bob - 5; y0 = y1 - hgt; cx = (x0 + x1) / 2
    d.rounded_rectangle([x0 + 7, y0 + 9, x1 + 7, y1 + 9], 36, fill=(20, 20, 40, 150))
    d.rounded_rectangle([x0, y0, x1, y1], 36, fill=(255, 214, 60, 255), outline=OUT, width=6)
    def line(txt, f, yc, col):          # centred on (cx, yc) by its real ink box (Latin and Arabic fonts sit differently)
        b = d.textbbox((0, 0), txt, font=f); d.text((cx - (b[0] + b[2]) / 2, yc - (b[1] + b[3]) / 2), txt, font=f, fill=col)
    pulse = 1 + 0.06 * math.sin(k * 7)
    line('FOLLOW' if LANG == 'en' else 'تابعنا', F(BIG, int(62 * pulse)), y0 + 50, (44, 34, 52))
    line(HANDLE, F(REG, 42), y0 + 114, (44, 34, 52))
    if nxt: line(nxt, F(REG, 40), y0 + 170, (150, 40, 50))

# ---------------------------------------------------------------- load the build
SCENES = []; MATI = []; ANCHORS = {}; EVENTS = {}; MERGE = {}; LABELS = {}; sfx = None
AUTO_FOLLOW = False; NEXT = {}; FOLLOW_SECS = 3.0; TAIL = None      # a build may set these (see the header)
_ENGINE_BG = make_bg
exec(compile(open(BUILD).read(), BUILD, 'exec'), globals())
OWN_BG = make_bg is not _ENGINE_BG          # the build drew its own place (see PLACE NOTE in the header)
L = LABELS.get(LANG, {})
ai = []; _p = 0
for a in ANCHORS[LANG]: _p = a if isinstance(a, int) else find(a, _p + (1 if ai else 0)); ai.append(_p)   # word, or word index
assert len(ai) == len(SCENES) == len(MATI), (len(ai), len(SCENES), len(MATI))
SC = [max(0, ST[i] - 0.12) for i in ai] + [END + (TAIL if TAIL is not None else (0.5 if AUTO_FOLLOW else 1.9))]
SC[0] = 0
if STORY and not AUTO_FOLLOW: SC = SC[:-1]; SCENES = SCENES[:-1]; SC[-1] = SC[-1] + 0.5
DUR = SC[-1]
EVT = {k: ST[find(w)] for k, w in EVENTS.get(LANG, {}).items()}
_m = {}; _c = 0
for w, n, s in MERGE.get(LANG, []): _c = find(w, _c); _m[_c] = (n, s); _c += n
TOK = []; _i = 0
while _i < len(WORDS):
    if _i in _m: n, s = _m[_i]; TOK.append((s, ST[_i])); _i += n
    else: TOK.append((WORDS[_i], ST[_i])); _i += 1
TEND = END if not STORY else SC[-1] - 0.5

# ---------------------------------------------------------------- captions (word by word, current word bold)
def cap_chunks():
    ch = []; cur = []
    f = F(BIG, 74)
    dd = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    for k, (w, st) in enumerate(TOK):
        cand = cur + [k]
        width = sum(dd.textlength(TOK[q][0], font=f) for q in cand) + 22 * (len(cand) - 1)
        if cur and (width > 780 or len(cand) > 4): ch.append(cur); cand = [k]
        cur = cand
        if w[-1] in '.?!,،؟': ch.append(cur); cur = []
    if cur: ch.append(cur)
    return ch
CH = cap_chunks()
def captions(img, tm):
    d = ImageDraw.Draw(img)
    c = None
    for n, ch in enumerate(CH):
        st = TOK[ch[0]][1]; en = TOK[CH[n + 1][0]][1] if n + 1 < len(CH) else TEND + 0.4
        if st - 0.05 <= tm < en: c = ch; break
    if not c: return
    fb, fr = F(BIG, 74), F(REG, 70)
    shown = [q for q in c if TOK[q][1] - 0.05 <= tm]
    cur = shown[-1] if shown else None
    ws = [(q, d.textlength(TOK[q][0], font=fb)) for q in c]
    total = sum(w for _, w in ws) + 22 * (len(ws) - 1)
    y = 340
    x = (W - total) / 2 if LANG == 'en' else (W + total) / 2
    for q, wdt in ws:
        if q in shown:
            f = fb if q == cur else fr
            col = (255, 255, 255) if q == cur else (240, 240, 245)
            tw = d.textlength(TOK[q][0], font=f)
            xx = x + (wdt - tw) / 2 if LANG == 'en' else x - wdt + (wdt - tw) / 2
            d.text((xx + 4, y + 6), TOK[q][0], font=f, fill=(20, 20, 40))
            d.text((xx, y), TOK[q][0], font=f, fill=col, stroke_width=5, stroke_fill=(40, 30, 50))
        x = x + wdt + 22 if LANG == 'en' else x - wdt - 22

# ---------------------------------------------------------------- frame
def scene_at(tm):
    for k in range(len(SCENES)):
        if SC[k] <= tm < SC[k + 1]: return k
    return len(SCENES) - 1
def frame(fi):
    tm = fi / FPS
    k = scene_at(tm); u = tm - SC[k]; D = SC[k + 1] - SC[k]
    mi = MATI[k]
    if mi not in BG: BG[mi] = make_bg(MATS[mi])
    img = BG[mi].copy(); t = T(img)
    random.seed(k * 1000 + fi)
    SCENES[k](t, u, D, None)
    im = img.convert('RGB').reduce(S)
    # camera: punch-in at cut, then slow push
    z = 1.16 + 0.07 * (u / max(D, 1)) + 0.10 * (1 - ease(u / 0.3))
    if z > 1.001:
        cw, ch_ = W / z, H / z; cx = 470; cy = min(H - ch_ / 2, max(ch_ / 2, 1010))
        im = im.resize((W, H), Image.BILINEAR, box=(cx - cw / 2, cy - ch_ / 2, cx + cw / 2, cy + ch_ / 2))
    captions(im, tm)
    return im.tobytes()

# ---------------------------------------------------------------- frame
def scene_at(tm):
    for k in range(len(SCENES)):
        if SC[k] <= tm < SC[k + 1]: return k
    return len(SCENES) - 1
def frame(fi):
    global CAMZ, NOW_T
    tm = fi / FPS
    k = scene_at(tm); u = tm - SC[k]; D = SC[k + 1] - SC[k]
    mi = MATI[k]
    if mi not in BG: BG[mi] = make_bg(MATS[mi])
    img = BG[mi].copy(); t = T(img)
    random.seed(k * 1000 + fi)
    # camera: punch-in at each cut, then a slow push. Known before the scene is drawn, so that slabel() and the label
    # check can work on the finished picture (to_screen, to_drawn).
    z = CAMZ = 1.16 + 0.07 * (u / max(D, 1)) + 0.10 * (1 - ease(u / 0.3)); NOW_T = tm
    SCENES[k](t, u, D)
    im = img.convert('RGB').reduce(S)
    cw, ch_ = W / z, H / z; cx = 470; cy = min(H - ch_ / 2, max(ch_ / 2, 1010))
    im = im.resize((W, H), Image.BILINEAR, box=(cx - cw / 2, cy - ch_ / 2, cx + cw / 2, cy + ch_ / 2))
    captions(im, tm)
    if AUTO_FOLLOW and not STORY and tm >= DUR - FOLLOW_SECS: follow_banner(im, tm - (DUR - FOLLOW_SECS))
    return im.tobytes()

# ---------------------------------------------------------------- audio
def popsnd(amp=0.5):
    t = tt(0.09); f = 1400 * np.exp(-30 * t) + 250
    return (amp * (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-45 * t) + noise(0.09, 0.6, 60))).astype(np.float32)
def hum(L_, amp=0.025):
    return (amp * np.sin(2 * np.pi * 60 * tt(L_)) * (1 + 0.3 * np.sin(2 * np.pi * 2 * tt(L_)))).astype(np.float32)
def build_audio(path):
    a = Audio(DUR + 0.5)
    beat = 60 / 116; prog = [(0, 4, 7), (5, 9, 12), (7, 11, 14), (5, 9, 12)]
    root = random.Random(SLUG).choice([58, 60, 62, 63, 65])   # a different key per build
    for i in range(int(DUR / (beat / 2))):
        ch = prog[(i // 8) % 4]; n = ch[(i * 2 + (i // 2)) % 3]
        a.put(i * beat / 2, tone(440 * 2 ** ((root + n - 69) / 12), 0.5, 0.05, 9, (1, .5, .3, .15)))
        if i % 4 == 0: a.put(i * beat / 2, tone(440 * 2 ** ((root - 24 + ch[0] - 69) / 12), 0.8, 0.09, 4, (1, .5)))
        if i % 4 == 2: a.put(i * beat / 2, noise(0.05, 0.03, 60))
    for k in range(1, len(SCENES)): a.put(max(0, SC[k] - 0.15), whoosh(0.4, 0.10))
    if sfx: sfx(a)
    if AUTO_FOLLOW and not STORY: a.put(max(0, DUR - FOLLOW_SECS), popsnd(0.5))
    vw = path + '.v.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(BDIR, f'{SLUG}-{LANG}.mp3'), '-af', f'atempo={VOICE_SPEED}', '-ac', '1', '-ar', str(SR), vw], check=True)
    with wave.open(vw) as wf: v = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(vw)
    if STORY: v = v[:int((SC[-1] - 0.4) * SR)]; v[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
    a.a /= max(1e-6, np.abs(a.a).max()); a.a *= 0.22
    a.put(0.0, v / max(1e-6, np.abs(v).max()) * 0.9)
    a.save(path)

def safe_report(out=None):
    """Sum up the label check: print it, and for a video write <out>.safe.txt ("OK", or one line per label) for the gate."""
    rows = {}
    if os.path.exists(SAFE_LOG):
        for ln in open(SAFE_LOG, encoding='utf-8'):
            tm, txt, l, t_, r, b = ln.rstrip('\n').split('\t')
            e = rows.setdefault(txt, [0, float(tm), 1e9, 1e9, -1e9, -1e9])
            e[0] += 1; e[1] = min(e[1], float(tm)); e[2] = min(e[2], float(l)); e[3] = min(e[3], float(t_))
            e[4] = max(e[4], float(r)); e[5] = max(e[5], float(b))
        os.remove(SAFE_LOG)
    lines = [f'label "{txt}" leaves the phone safe area in {n} frame(s), first at {tm:.1f} s: ink x {l:.0f}-{r:.0f}, y {t_:.0f}-{b:.0f} '
             f'(allowed x {SAFE[0]}-{SAFE[2]}, y {SAFE[1]}-{SAFE[3]})' for txt, (n, tm, l, t_, r, b) in rows.items()]
    if out:
        with open(out + '.safe.txt', 'w', encoding='utf-8') as f: f.write('\n'.join(lines) + '\n' if lines else 'OK\n')
    for ln in lines: print('SAFE AREA:', ln)
    if lines: print('SAFE AREA: FAIL. Put a label above the captions with slabel(), or move it, and render again.')
    else: print('SAFE AREA: ok, every label that was drawn stays inside the phone safe area')
    print('PLACE: ' + ('the build draws its own background' if OWN_BG else
                       'the workshop. Fine for a "Why" or a "Hidden feature"; a "What if" needs its own make_bg(kind), the gate fails it otherwise'))
    if out:                                 # the verdict travels inside the video, so the gate finds it wherever the file is copied
        tmp = out + '.tag.mp4'
        r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-c', 'copy', '-movflags', '+faststart',
                            '-metadata', 'comment=labels=' + ('FAIL' if lines else 'OK') + ' bg=' + ('own' if OWN_BG else 'workshop'), tmp])
        if r.returncode == 0 and os.path.getsize(tmp) > 1000: os.replace(tmp, out)
        else:
            print('SAFE AREA: the verdict could not be written into the video (the gate will only warn)')
            if os.path.exists(tmp): os.remove(tmp)

if __name__ == '__main__':
    os.makedirs('/home/user/draw', exist_ok=True)
    name = f'{SLUG}-{LANG}' + ('-story' if STORY else '')
    SAFE_LOG = f'/home/user/draw/{name}.safe.log'
    if os.path.exists(SAFE_LOG): os.remove(SAFE_LOG)
    if STILLS:
        for s in STILLS: Image.frombytes('RGB', (W, H), frame(int(float(s) * FPS))).save(f'/home/user/draw/{name}-{s}.png')
        safe_report()
        sys.exit()
    out = f'/home/user/draw/{name}.mp4'; wav = f'/home/user/draw/{name}.wav'
    build_audio(wav)
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest',
        '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for b in pool.imap(frame, range(int(DUR * FPS)), chunksize=6): pr.stdin.write(b)
    pr.stdin.close(); pr.wait(); os.remove(wav); safe_report(out); print('done', out, round(DUR, 2))
