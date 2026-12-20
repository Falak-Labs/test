# Build: "What if you plug 1 million Christmas lights into your house" -- first WHAT-IF chain pilot (Dec 20 2026).
# Format from the car-lights study (growth/trends/2026-12-20-car-lights-study.md): promise + picture in second 1,
# "So you / But" problem-fix chain, faceless mascot "you", comedy visual ending. Night street instead of the workshop.
import re as _re
def _plain(x): return _re.sub('[\u064B-\u0652\u0670\u0640]', '', x)   # strip Arabic diacritics (tashkeel rule, Dec 20)
def find(w, after=0):                       # '>So' = the NEXT 'So' after the previous anchor
    if w.startswith('>'): w, after = w[1:], after + 1
    for i in range(after, len(WORDS)):
        if _plain(WORDS[i]).startswith(_plain(w)): return i
    raise KeyError(w)

ANCHORS = {'en': ['If', 'But', 'Because', 'Your', 'So', 'Now', 'So', '>So', 'Which', 'So', 'The', 'At', 'Follow'],
           'ar': ['لو', 'بس', 'لأن', 'وجيرانك', 'فتمد', 'الحين', 'فتركب', 'فتحط', 'وهنا', 'فتخلي', 'الطيارة', 'نص', 'تابعنا']}
EVENTS = {'en': dict(space='astronauts', dark='dark', four='four', santa='Santa', saw='saw'),
          'ar': dict(space='رواد', dark='يطفي', four='أربع', santa='وبابا', saw='شاف')}
LABELS = {
 'en': dict(mil='1,000,000 LIGHTS', space='SEEN FROM SPACE', black='BLACKOUT!', kw='70 kW', street='= A WHOLE STREET',
            cable='PRIVATE CABLE', plant='POWER PLANT', smoke='SMOKE!', solar='SOLAR', sunset='SUNSET 4:00 PM', jet='JET MODE',
            runway='RUNWAY?!', morse='NOT A RUNWAY', saw='?!', mid='12:00 AM', only='ONLY HOUSE HE FOUND'),
 'ar': dict(mil='مليون لمبة', space='يبان من الفضاء', black='انقطاع!', kw='70 كيلوواط', street='= شارع كامل',
            cable='سلك خاص', plant='محطة كهرباء', smoke='دخان!', solar='طاقة شمسية', sunset='الغروب 4:00', jet='وضع الطيارة',
            runway='مدرج؟!', morse='مو مدرج', saw='؟!', mid='12:00 الليل', only='البيت الوحيد اللي لقاه'),
}

def sfx(a):
    a.put(0.15, thud(0.5)); a.put(0.25, ding(0.12))
    a.put(EVT['dark'] - 0.05, thud(0.8))
    a.put(SC[2] + 0.4, ding(0.08))
    a.put(SC[5] + 0.2, hum(SC[6] - SC[5] - 0.2, 0.06))
    a.put(SC[7] + 0.3, hum(SC[8] - SC[7] - 0.3, 0.09))
    for k in range(9): a.put(SC[9] + 0.6 + k * 0.32, ding(0.06 if k % 3 else 0.1))
    a.put(SC[10] + 0.3, whoosh(1.2, 0.18))
    for k in range(6): a.put(EVT['santa'] - 1.0 + k * 0.18, ding(0.05))

# ---------------------------------------------------------------- night street background (replaces the workshop)
MATS = [0, 1]                               # 0 = neighbours' windows lit, 1 = blackout
def make_bg(kind):
    img = Image.new('RGBA', (W * S, H * S), (20, 24, 60, 255)); t = T(img); d = t.d
    for y in range(0, 1560, 6): d.rectangle(sc([0, y, W, y + 6]), fill=mix((14, 18, 52), (70, 52, 120), y / 1560))
    r = random.Random(7)
    for _ in range(90):
        x, y = r.uniform(0, W), r.uniform(150, 1100); s = r.choice([2, 2, 3, 4])
        d.ellipse(sc([x - s, y - s, x + s, y + s]), fill=(255, 255, 240, r.randint(120, 255)))
    d.ellipse(sc([760, 470, 880, 590]), fill=(250, 246, 220)); d.ellipse(sc([735, 455, 850, 570]), fill=mix((14, 18, 52), (70, 52, 120), 0.33))
    for cx, w_, h_, c in [(40, 260, 300, (44, 40, 80)), (950, 300, 340, (48, 44, 88)), (-90, 200, 220, (36, 34, 70)), (1100, 220, 260, (36, 34, 70))]:
        x0, x1 = cx - w_ / 2, cx + w_ / 2; by = 1500
        t.poly([(x0 - 20, by - h_), (cx, by - h_ - 140), (x1 + 20, by - h_)], dk(c, .8), 5)
        t.rr(x0, by - h_, x1, by, 4, c, 5, False)
        for wx in (x0 + w_ * .2, x0 + w_ * .6):
            win = (255, 210, 110) if kind == 0 else (30, 30, 50)
            t.rr(wx, by - h_ * .7, wx + w_ * .22, by - h_ * .4, 4, win, 4, False)
    d.rectangle(sc([0, 1500, W, H]), fill=(222, 232, 250))
    for k in range(9): t.ell(k * 140 - 20, 1510, 110, 34, (236, 242, 255), 0, False)
    d.line(sc([0, 1500, W, 1500]), fill=OUT, width=5 * S)
    t.rr(-20, 1640, 1100, 1700, 6, (90, 96, 120), 0, False)   # road
    for k in range(8): d.rectangle(sc([k * 160, 1666, k * 160 + 80, 1674]), fill=(240, 220, 120))
    return img

RAIN = [(255, 70, 70), (255, 170, 40), (255, 235, 70), (90, 230, 110), (70, 170, 255), (200, 110, 255)]
def lights_pts(cx, by, w=520, h=330):
    x0, x1 = cx - w / 2, cx + w / 2; top = by - h; peak = top - 230
    pts = []
    for j, y in enumerate(range(int(top) + 24, int(by) - 10, 26)):
        for x in range(int(x0) + 16 + (j % 2) * 13, int(x1) - 8, 26): pts.append((x, y))
    for j, y in enumerate(range(int(peak) + 30, int(top), 24)):
        k = (y - peak) / (top - peak); hw = (w / 2 + 30) * k
        for x in range(int(cx - hw) + 14 + (j % 2) * 12, int(cx + hw) - 8, 24): pts.append((x, y))
    return pts
PTS = {}
_GL = {}
def glow(t, cx, cy, on):
    from PIL import ImageFilter
    k = round(on, 1)
    if k not in _GL:
        g = Image.new('RGBA', (300, 300), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([50, 60, 250, 240], fill=(255, 200, 110, int(150 * k)))
        _GL[k] = g.filter(ImageFilter.GaussianBlur(28)).resize((1100 * S // 2 * 2, 1000 * S // 2 * 2), Image.BILINEAR)
    g = _GL[k]; t.img.alpha_composite(g, (int(cx * S - g.width / 2), int(cy * S - g.height / 2)))
def house(t, u, cx=450, by=1500, on=1.0, mode='rain', blink=None, shake=0.0, panels=False, turbine=None, wall=(190, 120, 90)):
    if shake: cx += 6 * shake * math.sin(u * 70); by += 3 * shake * math.sin(u * 53)
    w, h = 520, 330; x0, x1 = cx - w / 2, cx + w / 2; top = by - h; peak = top - 230
    if on > 0: glow(t, cx, by - 250, on)
    t.rr(cx + 120, peak + 40, cx + 190, top - 40, 4, (150, 80, 70), 5, False)            # chimney
    t.rr(x0, top, x1, by, 4, wall, 6)
    t.poly([(x0 - 40, top + 10), (cx, peak), (x1 + 40, top + 10)], (110, 60, 70), 6)
    t.rr(cx - 50, by - 170, cx + 50, by, 8, (120, 70, 50), 5, False)
    for wx in (x0 + 50, x1 - 160):
        t.rr(wx, top + 70, wx + 110, top + 170, 6, (255, 220, 130) if on > 0 else (40, 40, 70), 5, False)
    if panels:
        for k in range(4):
            px = cx - 200 + k * 100
            t.poly([(px, top - 20), (px + 85, top - 20), (px + 70, top - 120), (px + 15, top - 120)], (50, 90, 190), 4)
            t.line([(px + 42, top - 20), (px + 42, top - 120)], (150, 190, 255), 3)
    if turbine is not None:
        hx, hy = cx + 155, peak - 70
        t.rr(hx - 8, hy, hx + 8, peak + 50, 3, (220, 220, 230), 4, False)
        for b in range(3):
            a = turbine + b * 2 * math.pi / 3
            t.thick([(hx, hy), (hx + math.cos(a) * 150, hy + math.sin(a) * 150)], (240, 240, 250), 16)
        t.ell(hx, hy, 18, 18, (200, 200, 210), 4, False)
    if on <= 0: return
    key = (cx, by)
    if key not in PTS: PTS[key] = lights_pts(cx, by)
    for n, (x, y) in enumerate(PTS.get(key) or lights_pts(cx, by)):
        if blink is not None and blink is not False and not blink: continue
        if blink is False: continue
        tw = 0.65 + 0.35 * math.sin(u * 5 + n * 1.7)
        c = RAIN[(n + int(u * 3)) % 6] if mode == 'rain' else (255, 240, 180)
        a = int(255 * on * tw)
        t.d.ellipse(sc([x - 7, y - 7, x + 7, y + 7]), fill=c + (a,))

def mascot(t, cx, by, s=1.0, armL=None, armR=None, coat=(220, 60, 60)):
    # "you": faceless mannequin in a beanie and scarf
    t.rr(cx - 34 * s, by - 120 * s, cx - 6 * s, by, 10 * s, (50, 50, 80), 4)
    t.rr(cx + 6 * s, by - 120 * s, cx + 34 * s, by, 10 * s, (50, 50, 80), 4)
    hL = armL or (cx - 70 * s, by - 130 * s); hR = armR or (cx + 70 * s, by - 130 * s)
    t.thick([(cx - 40 * s, by - 250 * s), hL], coat, 26 * s); t.thick([(cx + 40 * s, by - 250 * s), hR], coat, 26 * s)
    t.rr(cx - 55 * s, by - 280 * s, cx + 55 * s, by - 100 * s, 34 * s, coat, 5)
    t.rr(cx - 50 * s, by - 300 * s, cx + 50 * s, by - 265 * s, 14 * s, (60, 180, 120), 4, False)
    t.ell(cx, by - 350 * s, 52 * s, 56 * s, (226, 236, 232), 5)
    t.d.chord(sc([cx - 55 * s, by - 420 * s, cx + 55 * s, by - 330 * s]), 180, 360, fill=(60, 180, 120), outline=OUT, width=4 * S)
    t.ell(cx, by - 418 * s, 18 * s, 18 * s, (250, 250, 250), 4, False)

def meter(t, cx, cy, r, ang, smoke=0.0, u=0):
    t.rr(cx - r - 20, cy - r - 30, cx + r + 20, cy + r + 60, 20, (170, 175, 190), 6)
    t.ell(cx, cy, r, r, (245, 245, 235), 5, False)
    for k in range(9):
        a = math.pi * (0.8 + k * 0.175); t.line([(cx + math.cos(a) * r * .8, cy + math.sin(a) * r * .8), (cx + math.cos(a) * r * .95, cy + math.sin(a) * r * .95)], OUT, 5)
    t.d.arc(sc([cx - r * .8, cy - r * .8, cx + r * .8, cy + r * .8]), 300, 360, fill=(230, 60, 60), width=14 * S)
    t.thick([(cx, cy), (cx + math.cos(ang) * r * .75, cy + math.sin(ang) * r * .75)], (230, 60, 60), 10)
    t.ell(cx, cy, 16, 16, OUT, 0, False)
    for k in range(int(6 * smoke)):
        p = (u * 0.8 + k / 6) % 1
        rr_ = 30 + 60 * p
        t.d.ellipse(sc([cx - rr_ + 40 * math.sin(k + u), cy - r - 60 - 300 * p - rr_, cx + rr_ + 40 * math.sin(k + u), cy - r - 60 - 300 * p + rr_]), fill=(120, 120, 130, int(200 * (1 - p))))

def plant(t, cx, by, u):
    t.poly([(cx - 110, by), (cx - 80, by - 300), (cx + 80, by - 300), (cx + 110, by)], (200, 205, 215), 6)
    for k in range(3):
        p = (u * 0.5 + k / 3) % 1
        t.d.ellipse(sc([cx - 70 - 30 * p, by - 330 - 200 * p - 50, cx + 70 + 30 * p, by - 330 - 200 * p + 50]), fill=(235, 235, 245, int(220 * (1 - p))))
    t.rr(cx + 120, by - 180, cx + 300, by, 6, (150, 160, 180), 6)
    t.rr(cx + 220, by - 380, cx + 260, by - 180, 4, (190, 90, 80), 5, False)

def plane(t, x, y, s=1.0, ang=0.0, lights=True):
    def P(px, py):
        c, si = math.cos(ang), math.sin(ang); return (x + (px * c - py * si) * s, y + (px * si + py * c) * s)
    t.poly([P(-240, -20), P(200, -30), P(250, 0), P(200, 30), P(-240, 20)], (235, 238, 245), 6)
    t.poly([P(-20, 0), P(60, 0), P(-60, 170), P(-110, 170)], (200, 205, 220), 5)
    t.poly([P(-20, 0), P(60, 0), P(-60, -150), P(-110, -150)], (190, 195, 210), 5)
    t.poly([P(-240, -15), P(-190, -15), P(-230, -110), P(-260, -110)], (230, 70, 70), 5)
    for k in range(6): t.ell(*P(-120 + k * 50, -8), 9, 9, (120, 180, 240), 0, False)
    if lights:
        lx, ly = P(250, 10)
        t.d.polygon(sc([lx, ly, lx + 420 * math.cos(ang + .5), ly + 420 * math.sin(ang + .5), lx + 420 * math.cos(ang + .9), ly + 420 * math.sin(ang + .9)]), fill=(255, 250, 200, 70))

def sleigh(t, x, y, s, u):
    for k in range(4):
        rx = x + (220 + k * 120) * s; ry = y - 30 * s + 12 * s * math.sin(u * 8 + k)
        t.ell(rx, ry, 50 * s, 26 * s, (150, 100, 60), 4, False)
        t.ell(rx + 52 * s, ry - 30 * s, 20 * s, 18 * s, (150, 100, 60), 4, False)
        t.line([(rx + 50 * s, ry - 46 * s), (rx + 40 * s, ry - 80 * s), (rx + 25 * s, ry - 90 * s)], (110, 70, 40), 5 * s)
        t.line([(rx + 60 * s, ry - 46 * s), (rx + 70 * s, ry - 82 * s), (rx + 85 * s, ry - 92 * s)], (110, 70, 40), 5 * s)
        for lg in (-30, -10, 20, 38): t.line([(rx + lg * s, ry + 20 * s), (rx + (lg - 8) * s, ry + 52 * s)], (110, 70, 40), 6 * s)
        if k == 3: t.ell(rx + 70 * s, ry - 30 * s, 9 * s, 9 * s, (255, 60, 60), 3, False)
    t.line([(x + 120 * s, y - 20 * s), (x + 600 * s, y - 40 * s)], (120, 80, 50), 4)
    t.poly([(x - 80 * s, y - 60 * s), (x + 130 * s, y - 60 * s), (x + 150 * s, y + 20 * s), (x - 60 * s, y + 20 * s)], (200, 40, 50), 5)
    t.line([(x - 100 * s, y + 40 * s), (x + 170 * s, y + 40 * s), (x + 190 * s, y + 20 * s)], (230, 190, 60), 8 * s)
    santa(t, x + 10 * s, y - 60 * s, s * 0.7)

def santa(t, cx, by, s):
    t.rr(cx - 60 * s, by - 170 * s, cx + 60 * s, by, 40 * s, (210, 40, 50), 5)
    t.ell(cx, by - 220 * s, 50 * s, 50 * s, (240, 200, 170), 5, False)
    t.d.chord(sc([cx - 56 * s, by - 250 * s, cx + 56 * s, by - 140 * s]), 0, 180, fill=(250, 250, 250), outline=OUT, width=4 * S)
    t.poly([(cx - 54 * s, by - 240 * s), (cx + 54 * s, by - 240 * s), (cx + 70 * s, by - 330 * s)], (210, 40, 50), 4)
    t.ell(cx + 70 * s, by - 330 * s, 14 * s, 14 * s, (250, 250, 250), 3, False)

# ---------------------------------------------------------------- scenes
def sc0(t, u, D):                     # 1,000,000 lights -> seen from space
    k = ease(u / 0.4)
    house(t, u, cx=390, on=k)
    mascot(t, 770, 1560, 0.8, armL=(690, 1480))
    t.thick([(690, 1480), (640, 1490)], (40, 40, 40), 10); t.rr(630, 1470, 665, 1505, 6, (240, 240, 240), 3, False)
    label(t, 450, 700, L['mil'], u / 0.8, (255, 214, 60), 92)
    ts = EVT['space'] - SC[0]
    if u > ts:
        sx = lerp(120, 300, (u - ts) / 3); t.rr(sx - 40, 560, sx + 40, 610, 8, (200, 200, 210), 4); t.rr(sx - 120, 570, sx - 45, 600, 3, (60, 90, 170), 3, False); t.rr(sx + 45, 570, sx + 120, 600, 3, (60, 90, 170), 3, False)
        t.line([(sx, 610), (440, 900)], (255, 240, 150, 120), 6)
        label(t, 450, 830, L['space'], (u - ts) / 0.8, (120, 220, 255), 76, rot=-3)

def sc1(t, u, D):                     # flip the switch -> street dark
    td = EVT['dark'] - SC[1]
    off = u > td
    house(t, u, cx=390, on=0 if off else ease(u / 0.3))
    t.rr(650, 1250, 750, 1400, 10, (230, 230, 220), 5)
    lv = -0.6 if u < td - 0.4 else 0.6
    t.thick([(700, 1325), (700 + 70 * math.sin(lv), 1325 - 70 * math.cos(lv))], (230, 60, 60), 16)
    mascot(t, 800, 1560, 0.8, armL=(730, 1300))
    if off:
        t.d.rectangle(sc([0, 0, W, H]), fill=(0, 0, 30, 110))
        stamp(t, 450, 760, L['black'], (u - td) / 1.0, (255, 80, 80), rot=-6)
def bg1(): pass

def sc2(t, u, D):                     # 70 kW = a whole street
    house(t, u, on=0)
    meter(t, 450, 1010, 170, -math.pi * 0.2 + 0.05 * math.sin(u * 30))
    label(t, 450, 720, L['kw'], u / 0.7, (255, 214, 60), 120)
    for k in range(7):
        x = 110 + k * 115; on = u < 1.6 + k * 0.25
        t.rr(x - 40, 1380, x + 40, 1450, 4, (190, 120, 90), 4, False); t.poly([(x - 50, 1385), (x, 1340), (x + 50, 1385)], (110, 60, 70), 4)
        t.rr(x - 14, 1400, x + 14, 1425, 3, (255, 220, 130) if on else (40, 40, 70), 3, False)
    label(t, 450, 1290, L['street'], (u - 1.2) / 0.8, (255, 255, 255), 64)

def sc3(t, u, D):                     # neighbours with candles
    house(t, u, on=0)
    for k, x in enumerate((250, 420, 620)):
        mascot(t, x, 1580, 0.7, armR=(x + 40, 1430), coat=[(70, 120, 200), (150, 90, 190), (90, 160, 90)][k])
        t.rr(x + 32, 1380, x + 50, 1440, 4, (250, 245, 230), 3, False)
        fl = 1 + 0.2 * math.sin(u * 20 + k)
        t.ell(x + 41, 1366, 9 * fl, 18 * fl, (255, 200, 60), 2, False)
    label(t, 450, 760, '...', u / 0.6, (255, 255, 255), 140)

def sc4(t, u, D):                     # private cable to the power plant
    house(t, u, cx=300, by=1500, on=0)
    plant(t, 760, 1500, u)
    k = ease(u / 2.0)
    pts = [(470, 1180), (560, 1100), (640, 1150), (700, 1250)]
    n = max(2, int(len(pts) * k) + 1)
    t.thick(pts[:n], (40, 40, 40), 14)
    label(t, 420, 720, L['cable'], u / 0.8, (255, 214, 60), 90)
    label(t, 640, 880, L['plant'], (u - 0.8) / 0.8, (255, 255, 255), 54)

def sc5(t, u, D):                     # lights on, meter smokes
    house(t, u, cx=330, on=1)
    sp = u * (4 + u * 4)
    meter(t, 690, 1250, 130, sp, smoke=min(1, u / 2.5), u=u)
    if u > 2.2: stamp(t, 690, 800, L['smoke'], (u - 2.2) / 1.0, (255, 120, 60), rot=8)

def sc6(t, u, D):                     # solar panels; sun sets at four
    t4 = EVT['four'] - SC[6]
    sy = 620 + 900 * ease(max(0, (u - 1.0) / max(0.5, t4 - 0.5)))
    t.d.ellipse(sc([770 - 70, sy - 70, 770 + 70, sy + 70]), fill=(255, 200, 70), outline=OUT, width=5 * S)
    house(t, u, on=1 if sy < 1300 else 0.25, panels=True)
    label(t, 450, 720, L['solar'], u / 0.7, (120, 200, 255), 90)
    if u > t4 - 0.4: label(t, 450, 860, L['sunset'], (u - t4 + 0.4) / 0.8, (255, 160, 80), 70)

def sc7(t, u, D):                     # wind turbine on the chimney -> jet engine
    house(t, u, on=1, turbine=u * (3 + u * 2), shake=min(1, u / 2))
    for k in range(5):
        p = (u * 1.5 + k / 5) % 1
        t.line([(120 + 700 * p, 700 + k * 40), (220 + 700 * p, 700 + k * 40)], (220, 230, 255, int(200 * (1 - p))), 6)
    if u > 1.8: label(t, 450, 860, L['jet'], (u - 1.8) / 0.8, (255, 214, 60), 90, rot=-4)

def sc8(t, u, D):                     # a plane thinks the roof is the runway
    house(t, u, on=1)
    k = ease(u / max(1.0, D))
    plane(t, lerp(-150, 330, k), lerp(560, 860, k), 0.9, 0.18)
    if u > D * 0.5: label(t, 450, 720, L['runway'], (u - D * 0.5) / 0.8, (255, 90, 90), 110, rot=5)

MORSE = '-. --- -'          # N O T
def sc9(t, u, D):                     # Morse code: not a runway
    seq = []
    for ch in MORSE:
        if ch == ' ': seq += [0, 0, 0]
        elif ch == '.': seq += [1, 0]
        else: seq += [1, 1, 1, 0]
    on = seq[int(u / 0.16) % len(seq)] if u > 0.5 else 1
    house(t, u, on=1 if on else 0, mode='warm' if on else 'rain')
    plane(t, 330 + u * 20, 900 - u * 10, 0.8, 0.12, lights=True)
    shown = MORSE[:min(len(MORSE), int(u / 0.5))]
    label(t, 450, 640, shown + ' ', 1, (255, 255, 255), 170)
    if u > 2.2: label(t, 450, 880, L['morse'], (u - 2.2) / 0.8, (255, 214, 60), 90)

def sc10(t, u, D):                    # plane pulls up; somebody else saw
    house(t, u, on=1)
    plane(t, 400 + u * 260, 800 - u * 170, 0.9, -0.35)
    ts = EVT['saw'] - SC[10]
    if u > ts - 0.6:
        k = (u - ts + 0.6) / 2.0
        sleigh(t, lerp(820, 420, k), 600 + 30 * math.sin(u * 3), 0.42, u)
        label(t, 300, 760, L['saw'], (u - ts) / 0.8, (255, 214, 60), 140)

def sc11(t, u, D):                    # midnight: reindeer on the roof, Santa
    house(t, u, on=1)
    k = ease(u / 1.6)
    sleigh(t, lerp(900, 230, k), lerp(600, 940, k), 0.55, u)
    label(t, 450, 700, L['mid'], u / 0.8, (255, 255, 255), 90)
    tsn = EVT['santa'] - SC[11]
    if u > tsn: label(t, 450, 820, L['only'], (u - tsn) / 0.8, (255, 214, 60), 66, rot=-3)
    for n in range(40):
        x = (n * 97 + u * 30) % W; y = (n * 211 + u * 120) % 1500
        t.d.ellipse(sc([x - 4, y - 4, x + 4, y + 4]), fill=(255, 255, 255, 200))

def sc12(t, u, D):                    # follow
    follow_card(t, u, lambda t, u: house(t, u, cx=450, by=1500, on=1))

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10, sc11, sc12]
MATI = [0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0]
