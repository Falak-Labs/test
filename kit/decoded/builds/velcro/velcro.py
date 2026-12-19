# Build 218: "Velcro was invented because of a dog walk" (decoded style, Dec 19 2026 midday run). Run with ../../decoded.py.
# Facts: Swiss engineer George de Mestral, 1941 hike in the Alps, burdock burrs on his dog; under a microscope: hooks on the
# burr catching loops; about ten years of work (patent 1955); name from French velours (velvet) + crochet (hook); nylon loops
# are heat-set and cut on one side to make hooks; NASA astronauts used it to hold objects in zero gravity (Apollo era).
# ANCHORS are word indexes (first words: Velcro, In, He, He, He, Here's, For, The, Press, Its, Follow).
ANCHORS = {'en': [0, 8, 32, 51, 77, 92, 110, 134, 142, 163, 179],
           'ar': [0, 8, 24, 37, 56, 67, 79, 95, 101, 113, 126]}
EVENTS = {'en': dict(laugh='laughed', rip='rip.', snip='snipped'),
          'ar': dict(laugh='ضحكوا', rip='الصوت', snip='تنقص')}
LABELS = {
 'en': dict(hook='A DOG WALK?!', y41='1941', alps='THE ALPS', hl='HOOKS + LOOPS', haha='HA HA!', yrs='10 YEARS', v1='VELOURS', v2='CROCHET',
            name='VELCRO', s1='1  WEAVE LOOPS', s2='2  HEAT + SNIP', s3='3  SOFT LOOPS', rip='RRRIP!', space='SPACE!', grab='GRAB!'),
 'ar': dict(hook='مشوار مع كلب؟!', y41='1941', alps='جبال الألب', hl='خطاطيف + حلقات', haha='هههه!', yrs='10 سنين', v1='فيلور', v2='كروشيه',
            name='فيلكرو', s1='1  حياكة حلقات', s2='2  تسخين وقص', s3='3  حلقات ناعمة', rip='رررررب!', space='الفضاء!', grab='تمسك!'),
}
exec(open(os.path.join(HERE, 'props.py')).read())
HOOKC = (60, 70, 90); LOOPC = (240, 240, 235); BURR = (150, 120, 60)

def sfx(a):
    a.put(EVT['laugh'], tone(520, .4, .08, 6)); a.put(EVT['snip'], thud(0.3)); a.put(SC[3] + 0.4, ding(0.1))
    a.put(EVT['rip'], noise(0.7, 0.35, 3, 2)); a.put(SC[4] + 0.2, ding(0.08)); a.put(SC[9], ding(0.1))

def burr(t, x, y, r=22):
    for k in range(10):
        a = k * math.pi / 5
        t.line([(x, y), (x + math.cos(a) * r * 1.5, y + math.sin(a) * r * 1.5)], dk(BURR, .7), 4)
    t.ell(x, y, r, r, BURR, 4, False)

def dog(t, cx, by, s=1.0, u=0.0, burrs=8):
    wag = math.sin(u * 10) * 0.5
    t.thick([(cx + 120 * s, by - 170 * s), (cx + 170 * s + 30 * wag * s, by - 260 * s)], (220, 160, 90), 20 * s)
    for lx in (-80, -40, 50, 90): t.rr(cx + lx * s - 14 * s, by - 90 * s, cx + lx * s + 14 * s, by, 8 * s, (220, 160, 90), 4)
    t.ell(cx, by - 140 * s, 140 * s, 70 * s, (230, 170, 100), 5)
    t.ell(cx - 140 * s, by - 220 * s, 70 * s, 62 * s, (230, 170, 100), 5)
    t.ell(cx - 170 * s, by - 280 * s, 26 * s, 42 * s, (150, 100, 60), 4, False); t.ell(cx - 100 * s, by - 280 * s, 26 * s, 42 * s, (150, 100, 60), 4, False)
    t.ell(cx - 195 * s, by - 205 * s, 16 * s, 12 * s, OUT, 0, False)
    t.ell(cx - 150 * s, by - 230 * s, 7 * s, 9 * s, OUT, 0, False)
    t.d.arc(sc([cx - 200 * s, by - 210 * s, cx - 150 * s, by - 180 * s]), 20, 160, fill=OUT, width=int(4 * S))
    rnd = random.Random(11)
    for q in range(burrs): burr(t, cx - 100 * s + rnd.random() * 220 * s, by - 190 * s + rnd.random() * 90 * s, 14 * s)

def strip(t, x0, y0, x1, y1, col, kind, u=0.0):
    t.rr(x0, y0, x1, y1, 10, col, 5)
    n = int((x1 - x0) / 34)
    for q in range(n):
        x = x0 + 20 + q * 34
        if kind == 'hook':
            t.line([(x, y0), (x, y0 - 30), (x + 12, y0 - 40), (x + 18, y0 - 28)], HOOKC, 6)
        else:
            t.d.arc(sc([x - 14, y1 - 6, x + 14, y1 + 30]), 0, 360, fill=(200, 200, 195), width=5 * S)

def sc0(t, u, D):                      # hook: a dog with burrs, and a Velcro strap
    dog(t, 400, 1430, 1.2, u, 10)
    strip(t, 170, 900, 640, 960, (60, 70, 90), 'hook')
    label(t, 400, 760, L['hook'], (u - 0.5) / 0.8, (255, 214, 60), 86, rot=-3)

def mountains(t):
    t.poly([(60, 1220), (260, 880), (460, 1220)], (130, 150, 190), 5); t.poly([(220, 950), (260, 880), (300, 950)], (250, 250, 255), 0)
    t.poly([(300, 1220), (520, 920), (740, 1220)], (110, 130, 175), 5); t.poly([(470, 990), (520, 920), (570, 990)], (250, 250, 255), 0)

def sc1(t, u, D):                      # 1941, a hike in the Alps, dog covered in burrs
    label(t, 400, 690, L['y41'], u / 0.8, (255, 214, 60), 130)
    mountains(t)
    person(t, 160, 1530, 0.75, (200, 70, 60), (90, 60, 40), armL=(80, 1300))
    t.line([(80, 1300), (60, 1540)], (130, 90, 60), 8)
    dog(t, 470, 1520, 0.8, u, int(min(10, u * 3)))
    label(t, 470, 860, L['alps'], (u - 1.0) / 0.8, (255, 255, 255), 56)

def sc2(t, u, D):                      # microscope: hooks grabbing loops of fur
    cx, cy, R = 380, 1150, 250
    t.ell(cx, cy, R, R, (235, 245, 235), 0, False)
    for q in range(6):
        x = 180 + q * 80
        t.d.arc(sc([x - 40, 1160, x + 40, 1300]), 180, 360, fill=(240, 200, 150), width=8 * S)
    k = ease(u / 2.5)
    for q in range(6):
        x = 180 + q * 80; y = lerp(940, 1150, k)
        t.line([(x, y - 60), (x, y), (x + 22, y + 16), (x + 34, y - 2)], dk(BURR, .7), 9)
    t.d.ellipse(sc([cx - R, cy - R, cx + R, cy + R]), outline=OUT, width=14 * S)
    label(t, 400, 740, L['hl'], (u - 0.5) / 0.8, (255, 214, 60), 80)
    if u > 2.5: label(t, 380, 1470, L['grab'], (u - 2.5) / 0.6, (255, 255, 255), 70, rot=6)

def sc3(t, u, D):                      # what if fabric could do it? people laughed; ten years
    tl = EVT['laugh'] - SC[3]
    lightbulb(t, 400, 1000, u / 0.8)
    if u > tl:
        for q in range(3): label(t, 180 + q * 220, 1260 + 30 * math.sin(u * 8 + q), L['haha'], (u - tl - q * .2) / .5, (255, 160, 200), 56, rot=(q - 1) * 10)
    if u > tl + 1.5:
        yrs = 1941 + int(min(10, (u - tl - 1.5) * 4))
        calendar(t, 400, 1450, str(yrs))
        if yrs >= 1951: label(t, 400, 740, L['yrs'], (u - tl - 4) / .8, (255, 214, 60), 100)

def sc4(t, u, D):                      # VELours + CROchet = VELCRO
    label(t, 260, 900, L['v1'], u / 0.6, (200, 140, 255), 64)
    label(t, 560, 1040, L['v2'], (u - 1.6) / 0.6, (120, 220, 255), 64)
    if u > 3.0:
        k = ease((u - 3) / 0.6)
        t.rr(160, 1180, 640, 1360, 30, (255, 214, 60), 7)
        t.text(400, 1278, L['name'], int(96 * k) + 1, (230, 50, 60, 255), 8)

def sc5(t, u, D):                      # nylon thread woven into tape with standing loops
    label(t, 400, 690, L['s1'], u / 0.8, (255, 214, 60), 88)
    machine(t, 90, 880, 310, 1180, (90, 170, 220), u)
    for q in range(5): t.line([(310, 960 + q * 40), (660, 1250 + q * 8)], (250, 250, 245, 220), 3)
    k = min(1, u / 3)
    x1 = 230 + 430 * k
    t.rr(230, 1300, x1, 1360, 8, (240, 240, 235), 5)
    for q in range(int((x1 - 240) / 34)):
        x = 250 + q * 34
        t.d.arc(sc([x - 14, 1260, x + 14, 1310]), 180, 360, fill=(200, 200, 195), width=5 * S)

def sc6(t, u, D):                      # loops heated stiff, then snipped on one side: hooks
    label(t, 400, 690, L['s2'], u / 0.8, (255, 120, 120), 88)
    ts = EVT['snip'] - SC[6]
    heat = ease(u / 1.5)
    t.rr(150, 1250, 650, 1330, 8, (60, 70, 90), 5)
    for q in range(12):
        x = 180 + q * 40
        snipped = u > ts and q < (u - ts) * 6
        col = mix((220, 220, 215), (255, 120, 80), heat) if not snipped else HOOKC
        if snipped: t.line([(x, 1250), (x, 1200), (x + 14, 1188), (x + 20, 1204)], col, 7)
        else: t.d.arc(sc([x - 16, 1180, x + 16, 1260]), 180, 360, fill=col, width=7 * S)
    for q in range(3):
        ph = (u * 1.2 + q / 3) % 1
        t.line([(220 + q * 150, 1450 - ph * 160), (240 + q * 150, 1420 - ph * 160), (220 + q * 150, 1390 - ph * 160)], (255, 150, 90), 7)
    if u > ts:
        sx = 180 + min(11, (u - ts) * 6) * 40
        t.ell(sx, 1150, 34, 22, (230, 70, 70), 5); t.ell(sx + 50, 1150, 34, 22, (230, 70, 70), 5)
        t.line([(sx + 10, 1130), (sx + 90, 1090)], (200, 205, 215), 10); t.line([(sx + 40, 1130), (sx + 100, 1110)], (200, 205, 215), 10)

def sc7(t, u, D):                      # the other tape keeps soft fuzzy loops
    label(t, 400, 690, L['s3'], u / 0.8, (130, 230, 120), 88)
    t.rr(150, 1150, 650, 1240, 10, (240, 240, 235), 5)
    for q in range(12):
        x = 180 + q * 40; w = 4 * math.sin(u * 5 + q)
        t.d.arc(sc([x - 18 + w, 1090, x + 18 + w, 1170]), 180, 360, fill=(200, 200, 195), width=6 * S)

def sc8(t, u, D):                      # press together: hooks grab loops; pull apart: rip
    tr = EVT['rip'] - SC[8]
    gap = 0 if u < tr else ease((u - tr) / 0.6) * 220
    k = ease(u / 1.2)
    top = lerp(880, 1110, k) - gap
    t.rr(150, top, 650, top + 70, 10, (60, 70, 90), 5)
    for q in range(12):
        x = 180 + q * 40
        t.line([(x, top + 70), (x, top + 100), (x + 12, top + 110), (x + 18, top + 98)], HOOKC, 6)
    t.rr(150, 1200, 650, 1270, 10, (240, 240, 235), 5)
    for q in range(12):
        x = 180 + q * 40
        t.d.arc(sc([x - 16, 1160, x + 16, 1220]), 180, 360, fill=(200, 200, 195), width=5 * S)
    label(t, 400, 760, L['grab'], (u - 1.2) / 0.6, (255, 214, 60), 90)
    if u > tr: stamp(t, 400, 1450, L['rip'], (u - tr) / 1.0, (230, 60, 60), rot=-6)

def astronaut(t, cx, cy, u):
    t.rr(cx - 90, cy - 40, cx + 90, cy + 180, 40, (245, 245, 250), 5)
    t.ell(cx, cy - 110, 95, 95, (245, 245, 250), 5)
    t.ell(cx, cy - 105, 65, 55, (60, 80, 130), 4, False); t.ell(cx - 20, cy - 125, 18, 12, (160, 190, 240), 0, False)
    t.thick([(cx + 80, cy + 20), (cx + 170, cy - 60 + 20 * math.sin(u * 2))], (245, 245, 250), 40)
    t.thick([(cx - 80, cy + 20), (cx - 160, cy + 80)], (245, 245, 250), 40)

def sc9(t, u, D):                      # space: Velcro keeps things from floating away
    t.d.rectangle(sc([90, 860, 680, 1560]), fill=(30, 30, 60))
    for q in range(25):
        rnd = random.Random(q); t.ell(100 + rnd.random() * 570, 870 + rnd.random() * 680, 3, 3, (255, 255, 255), 0, False)
    t.rr(120, 900, 230, 1500, 10, (200, 205, 215), 5)
    for q, c in enumerate([(240, 90, 90), (90, 200, 120), (250, 200, 60)]):
        y = 980 + q * 160
        t.rr(225, y, 250, y + 60, 4, (60, 70, 90), 3, False)
        t.rr(250, y - 10, 340, y + 70, 12, c, 5)
    astronaut(t, 440 + 20 * math.sin(u), 1200 + 25 * math.sin(u * 1.3), u)
    label(t, 400, 720, L['space'], u / 0.8, (120, 220, 255), 110)

def sc10(t, u, D):
    follow_card(t, u, lambda t, u: dog(t, 420, 1500, 1.0, u, 6))

SCENES = [sc0, sc1, sc2, sc3, sc4, sc5, sc6, sc7, sc8, sc9, sc10]
MATI = [0, 2, 1, 3, 0, 2, 3, 1, 0, 2, 0]
