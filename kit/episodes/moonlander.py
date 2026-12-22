"""Episode 180 - the lunar lander (STYLE v4, look 3).  A box that falls on the Moon has nothing to slow it down (almost no air, so a parachute is
no use); the rocket points its engine at the ground and fires all the way down; one fixed push fails (too weak it crashes, too strong it
climbs away), so the engine has a throttle like a gas pedal; the flight computer gets swamped (a programmer remembers an alarm on Apollo
eleven) and restarts only the important jobs, like steering the engine; the engine must shut off the moment the feet touch the ground, so long
probes under the feet light a lamp and the legs crumple a little; it lands by pushing against its own fall, gently; the crew could hover up to
two minutes and the last Apollo landing was in December 1972 (the researched entry in kit/series/LINEUP.md).
Care rules: cartoon landers only (no astronauts, no flag, no "space race"), "a programmer remembers" (never "NASA says"), no probe count, no
time zone, "the last Apollo landing" (never "seventh landing" or "last people on the Moon").

Sets: moon (hook: a crate falls; break1: thin air dots, a crossed-out parachute and a "?"; fix1: a dotted line to the ground, then the flame;
reveal: the landing with a fall arrow and a push arrow; closer: the lander on the ground with sparkles), thrust (break2: two landers with the
same push, one falls, one climbs away; fix2: a gas pedal, a thrust bar and a lander that rises and sinks), brain (break3: a chip and a job list
that fills up, an alarm lamp; fix3: a restart arrow and only the important jobs left), touch (break4: the engine still burning at touchdown;
fix4: probes, a lamp and legs that crumple), teaser (cta: a chess clock), stat (a hover timer and a calendar page), tag (the lander parked on
its probes beside a parking sign, with its lamp lit).
"""
import random

from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
GY = 1085.0                                             # the moon ground: its top edge
LX, LS = 540.0, 0.85                                    # the lander in the moon set: its middle and its size
CRX = 610.0                                             # where the crate lands


def e_lin(x):
    return x


# ---------------------------------------------------------------------------------------------- small pictures
def crate_icon(c, x, y, s=1.0, a=1.0, ang=0.0):
    """A wooden crate, (x, y) = the middle of its bottom, 120 wide and 110 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y - 55 * s)
    c.rotate(ang)
    c.scale(s, s)
    body = rr(-60, -55, 120, 110, 8)
    c.drawRRect(body, lin_paint(0, -55, 0, 55, ["#D97706", "#92400E"], None, a))
    for yy in (-18, 18):
        c.drawLine(-58, yy, 58, yy, P("#0B1220", 0.45 * a, stroke=3))
    c.drawLine(-50, -46, 50, 46, P("#FDE68A", 0.6 * a, stroke=8))
    c.drawLine(-50, 46, 50, -46, P("#FDE68A", 0.3 * a, stroke=5))
    c.drawRRect(body, P("#0B1220", 0.85 * a, stroke=5))
    c.restore()


def parachute_icon(c, x, y, s=1.0, a=1.0):
    """A parachute, (x, y) = where the strings meet at the bottom; the canopy is 340 wide, the whole thing 240 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    top = -240.0
    for sx in (-165, -85, 0, 85, 165):
        c.drawLine(sx, top + 110, 0, 0, P("#E2E8F0", 0.85 * a, stroke=4))
    oval = R(-170, top, 340, 220)
    for i in range(4):
        c.drawArc(oval, 180 + i * 45, 45, True, P("#EF4444" if i % 2 == 0 else "#F8FAFC", a))
    c.drawArc(oval, 180, 180, True, P("#0B1220", 0.85 * a, stroke=6))
    c.restore()


def speed_lines(c, x, y, ln, a=1.0):
    """Streaks above a falling thing: five lines going up from y, ln long at most."""
    if ln <= 3 or a <= 0.01:
        return
    for i, dx in enumerate((-48, -24, 0, 24, 48)):
        l_ = ln * (0.55 + 0.45 * ((i * 3) % 5) / 4.0)
        c.drawLine(x + dx, y, x + dx, y - l_, P("#E2E8F0", 0.55 * a, stroke=4, cap="round"))


def dust_puff(c, x, y, k, a=1.0, col="#CBD5E1", spread=1.0):
    """A cloud of moon dust at ground level; k 0..1 is how far it has gone."""
    if k <= 0.01 or k >= 1.0 or a <= 0.01:
        return
    fade = 1.0 - k
    ke = e_out(k)
    for dx, r0, dy in ((-95, 32, 0), (-48, 42, -14), (0, 50, -22), (52, 40, -10), (98, 30, 0)):
        c.drawCircle(x + dx * spread * (0.4 + 0.9 * ke), y + dy - 34 * ke, r0 * (0.5 + 0.8 * ke), P(col, 0.75 * fade * a))


def dust_blow(c, x, y, t, t0, a=1.0, spread=1.0):
    """Moon dust blown sideways along the ground by an exhaust, going on from t0."""
    if a <= 0.01 or t < t0:
        return
    for i in range(4):
        u = ((t - t0) * 1.1 + i / 4.0) % 1.0
        for sg in (-1, 1):
            c.drawCircle(x + sg * (50 + 230 * u * spread), y - 8 - 26 * u, 14 + 30 * u, P("#CBD5E1", 0.55 * (1 - u) * a))


def air_dots(c, x0, y0, x1, y1, a=1.0, t=0.0, n=7, seed=5):
    """A few pale dots floating about: almost no air."""
    if a <= 0.01:
        return
    rng = random.Random(seed)
    for i in range(n):
        x = rng.uniform(x0, x1) + 10 * math.sin(t * 1.3 + i)
        y = rng.uniform(y0, y1) + 8 * math.sin(t * 1.7 + 2 * i)
        c.drawCircle(x, y, rng.uniform(3.0, 5.5), P("#93C5FD", 0.85 * a))


def dotted_line(c, x, y0, y1, col, a=1.0, gap=24.0, r=4.5):
    if a <= 0.01 or y1 <= y0:
        return
    yy = y0
    while yy < y1:
        c.drawCircle(x, yy, r, P(col, a))
        yy += gap


def earth_icon(c, x, y, r, a=1.0):
    """The Earth seen from the Moon (a small blue ball with green patches)."""
    c.drawCircle(x, y, r + 9, P("#7DD3FC", 0.16 * a))
    c.drawCircle(x, y, r, lin_paint(x - r, y - r, x + r, y + r, ["#38BDF8", "#1D4ED8"], None, a))
    for dx, dy, w_, h_ in ((-0.30, -0.18, 0.46, 0.32), (0.22, 0.30, 0.40, 0.26), (0.34, -0.40, 0.26, 0.18)):
        c.drawOval(R(x + dx * r - w_ * r / 2, y + dy * r - h_ * r / 2, w_ * r, h_ * r), P("#4ADE80", 0.9 * a))
    c.drawCircle(x, y, r, P("#0B1220", 0.6 * a, stroke=3))


def touch_burst(c, x, y, t, a=1.0):
    """Short gold ticks that fan up from a footpad (it is about to touch)."""
    if a <= 0.01:
        return
    pulse = 0.5 + 0.5 * math.sin(t * 14.0)
    for ang in (-72, -36, 0, 36, 72):
        an = math.radians(ang)
        r0, r1 = 30.0, 52.0 + 14.0 * pulse
        c.drawLine(x + r0 * math.sin(an), y - r0 * math.cos(an), x + r1 * math.sin(an), y - r1 * math.cos(an), P(GOLD, 0.95 * a, stroke=6, cap="round"))


def lander_g(c, x, y, s, a, t, **kw):
    """lander_icon cut off at the ground line, so that an exhaust never shows through the Moon."""
    c.save()
    c.clipRect(R(0, 0, W, GY + 8.0))
    lander_icon(c, x, y, s, a, t, **kw)
    c.restore()


def gas_pedal(c, x, y, s=1.0, a=1.0, press=0.0):
    """A car's gas pedal seen from the front: a ribbed pad hinged to a floor plate; press 0..1 tips the pad away from us.
    (x, y) = the middle of the bottom of the plate; the pad is 120 wide and 260 tall when it is not pressed."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-110, -30, 220, 34, 12), P("#475569", a))
    c.drawRRect(rr(-110, -30, 220, 34, 12), P("#0B1220", 0.85 * a, stroke=4))
    k = clamp(press)
    h_ = lerp(260.0, 160.0, k)
    w_ = 120.0
    top = -34.0 - h_
    c.drawRRect(rr(-26, -48, 52, 24, 6), P("#94A3B8", a))
    pad = rr(-w_ / 2, top, w_, h_, 20)
    c.drawRRect(pad, lin_paint(0, top, 0, top + h_, ["#E2E8F0", "#64748B"], None, a))
    for i in range(1, 8):
        yy = top + h_ * i / 8.0
        c.drawLine(-w_ / 2 + 14, yy, w_ / 2 - 14, yy, P("#0B1220", 0.6 * a, stroke=7, cap="round"))
        c.drawLine(-w_ / 2 + 14, yy + 6, w_ / 2 - 14, yy + 6, P("#F8FAFC", 0.3 * a, stroke=3, cap="round"))
    c.drawRRect(pad, P("#0B1220", 0.85 * a, stroke=5))
    c.restore()


def thrust_bar(c, x, y0, y1, k, a=1.0, col="#FB923C"):
    """A tall bar (x = its middle, y0 = top, y1 = bottom) filled from the bottom up to k (0..1)."""
    if a <= 0.01:
        return
    w_ = 46.0
    c.drawRRect(rr(x - w_ / 2, y0, w_, y1 - y0, 14), P("#0B1220", 0.75 * a))
    h_ = (y1 - y0 - 12.0) * clamp(k)
    if h_ > 2:
        c.drawRRect(rr(x - w_ / 2 + 6, y1 - 6 - h_, w_ - 12, h_, 9), lin_paint(0, y1 - 6 - h_, 0, y1 - 6, ["#FDE047", col], None, a))
    c.drawRRect(rr(x - w_ / 2, y0, w_, y1 - y0, 14), P("#E2E8F0", 0.75 * a, stroke=3))


def chip_icon(c, x, y, s=1.0, a=1.0, glow=0.0, t=0.0):
    """A computer chip, (x, y) = its middle, 256 wide with its pins at s = 1; glow 0..1 turns it red."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for i in range(-3, 4):
        for px, py, pw, ph in ((i * 28 - 5, -128, 10, 30), (i * 28 - 5, 98, 10, 30), (-128, i * 28 - 5, 30, 10), (98, i * 28 - 5, 30, 10)):
            c.drawRect(R(px, py, pw, ph), P("#CBD5E1", a))
    body = rr(-100, -100, 200, 200, 22)
    c.drawRRect(body, lin_paint(0, -100, 0, 100, ["#334155", "#1E293B"], None, a))
    c.drawRRect(body, P(mix("#94A3B8", "#EF4444", glow), a, stroke=5))
    c.drawRRect(rr(-58, -58, 116, 116, 12), P(mix("#0F172A", "#7F1D1D", glow), a))
    c.drawRRect(rr(-58, -58, 116, 116, 12), P(mix("#38BDF8", "#EF4444", glow), 0.9 * a, stroke=3))
    for dx, dy in ((-26, -26), (26, -26), (-26, 26), (26, 26)):
        c.drawCircle(dx, dy, 7, P(mix("#38BDF8", "#FCA5A5", glow), 0.9 * a))
    c.drawLine(-26, -26, 26, 26, P(mix("#38BDF8", "#FCA5A5", glow), 0.5 * a, stroke=4))
    c.restore()
    if glow > 0.02:
        add_glow(c, x, y, 200 * s, "#EF4444", 0.45 * glow * a)


def job_row(c, x, y, w, col, fill, a=1.0, ok=0.0):
    """One job in the computer's list: a dark slot (w wide, 46 tall) with a coloured bar filled up to fill (0..1); ok 0..1 = a green frame."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x, y, w, 46, 12), P("#0B1220", 0.85 * a))
    if fill > 0.01:
        c.drawRRect(rr(x + 4, y + 4, (w - 8) * clamp(fill), 38, 9), P(col, a))
    c.drawRRect(rr(x, y, w, 46, 12), P(mix("#475569", "#34D399", ok), a, stroke=3 + 3 * ok))


def restart_arrow(c, x, y, r, a=1.0, ang=0.0, col="#34D399", w=14.0):
    """A round arrow (three quarters of a circle) that points clockwise; ang turns it."""
    if a <= 0.01 or r <= 1:
        return
    c.drawArc(R(x - r, y - r, 2 * r, 2 * r), ang, 270.0, False, P(col, a, stroke=w, cap="round"))
    e_ = math.radians(ang + 270.0)
    px, py = x + r * math.cos(e_), y + r * math.sin(e_)
    tx, ty = -math.sin(e_), math.cos(e_)
    nx, ny = math.cos(e_), math.sin(e_)
    poly(c, [(px + tx * 32, py + ty * 32), (px + nx * 22, py + ny * 22), (px - nx * 22, py - ny * 22)], col, a)


def power_icon(c, x, y, r, a=1.0, col="#EF4444"):
    """A round power button (a ring with the on-off sign)."""
    if a <= 0.01 or r <= 1:
        return
    c.drawCircle(x, y, r, P("#0B1220", 0.85 * a))
    c.drawCircle(x, y, r, P(col, a, stroke=r * 0.14))
    c.drawArc(R(x - r * 0.45, y - r * 0.45, r * 0.9, r * 0.9), -60.0, 300.0, False, P("#F8FAFC", a, stroke=r * 0.14, cap="round"))
    c.drawLine(x, y - r * 0.58, x, y - r * 0.08, P("#F8FAFC", a, stroke=r * 0.14, cap="round"))


def parking_sign(c, x, y, s=1.0, a=1.0):
    """A parking sign on a pole, (x, y) = the foot of the pole; the sign is 140 wide, its top 420 above the foot at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-8, -300, 16, 300, 4), P("#94A3B8", a))
    c.drawRRect(rr(-70, -420, 140, 140, 18), P("#1D4ED8", a))
    c.drawRRect(rr(-70, -420, 140, 140, 18), P("#F8FAFC", a, stroke=6))
    text(c, "P", 0, -312, 112, "#FFFFFF", "Poppins-Black", a=a)
    c.restore()


def pawn_icon(c, x, y, s=1.0, a=1.0, col="#F8FAFC"):
    """A chess pawn, (x, y) = the middle of its bottom, 76 wide and 160 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    ink = "#0B1220"
    c.drawRRect(rr(-38, -22, 76, 22, 8), P(col, a))
    poly(c, [(-24, -22), (24, -22), (14, -92), (-14, -92)], col, a)
    c.drawRRect(rr(-26, -108, 52, 18, 7), P(col, a))
    c.drawCircle(0, -132, 26, P(col, a))
    c.drawRRect(rr(-38, -22, 76, 22, 8), P(ink, 0.8 * a, stroke=3))
    poly(c, [(-24, -22), (24, -22), (14, -92), (-14, -92)], ink, 0.8 * a, stroke=3)
    c.drawRRect(rr(-26, -108, 52, 18, 7), P(ink, 0.8 * a, stroke=3))
    c.drawCircle(0, -132, 26, P(ink, 0.8 * a, stroke=3))
    c.restore()


# ---------------------------------------------------------------------------------------------- the episode
class LunarLander(Room5, Mix, EpisodeV2):
    BUILD_NO = 180
    LOOK = 3
    FIRST_SET = "moon"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "LUNAR LANDER", "ar_sa": "مركبة هبوط على القمر"}
    EMPH = {"en": ["FALLING", "BOX", "MOON", "NOTHING", "SLOW", "AIR", "PARACHUTE", "ROCKET", "POINTS", "GROUND", "FIRES", "DOWN", "FIXED",
                   "WEAK", "CRASHES", "STRONG", "CLIMBS", "THROTTLE", "GAS", "PEDAL", "PUSH", "COMPUTER", "SWAMPED", "PROGRAMMER", "ALARM",
                   "APOLLO", "RESTARTED", "IMPORTANT", "STEERING", "ENGINE", "SHUT", "FEET", "PROBES", "LAMP", "LEGS", "CRUMPLE", "FOLLOW",
                   "CHESS", "CLOCK", "PUSHING", "FALL", "GENTLY", "MINUTES", "DECEMBER", "CONGRATS", "LUNAR", "LANDER", "PARKS", "STICK",
                   "LIGHT"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["يسقط", "الصندوق", "القمر", "يبطّئه", "الهوا", "باراشوت", "صاروخ", "فيوجّهون", "للأرض",
                                                    "ويشغّلونه", "النزول", "ثابتة", "ضعيفة", "يتحطم", "قوية", "يطلع", "دواسة", "البنزين",
                                                    "الدفع", "كمبيوتر", "ينشغل", "مبرمج", "إنذار", "أبولو", "فأعاد", "المهم", "توجيه",
                                                    "المحرك", "يوقف", "الأقدام", "الأرض", "فمجسّات", "ضوء", "الأرجل", "تنضغط", "تابعنا",
                                                    "الشطرنج", "الصاروخ", "يدفع", "سقوطه", "بهدوء", "دقيقتين", "ديسمبر", "مبروك", "ومبروك",
                                                    "مركبة", "تركن", "بعصا", "وضوء"]]}
    KEYS = {"ar_sa": {
        ("hook", "FALLING"): "يسقط", ("hook", "NOTHING"): "شي", ("hook", "SLOW"): "يبط",
        ("break1", "AIR"): "الهوا", ("break1", "PARACHUTE"): "باراشوت", ("break1", "ROCKET"): "صاروخ",
        ("fix1", "POINTS"): "فيوجهون", ("fix1", "GROUND"): "للارض", ("fix1", "FIRES"): "ويشغلونه", ("fix1", "DOWN"): "النزول",
        ("break2", "FIXED"): "ثابته", ("break2", "WEAK"): "ضعيفه", ("break2", "CRASHES"): "يتحطم", ("break2", "STRONG"): "قويه",
        ("break2", "CLIMBS"): "يطلع",
        ("fix2", "THROTTLE"): "دواسه", ("fix2", "GAS"): "البنزين", ("fix2", "PUSH"): "الدفع",
        ("break3", "COMPUTER"): "كمبيوتر", ("break3", "SWAMPED"): "ينشغل", ("break3", "ALARM"): "انذار", ("break3", "APOLLO"): "ابولو",
        ("fix3", "RESTARTED"): "فاعاد", ("fix3", "IMPORTANT"): "المهم", ("fix3", "STEERING"): "توجيه", ("fix3", "ENGINE"): "المحرك",
        ("break4", "SHUT"): "يوقف", ("break4", "FEET"): "الاقدام", ("break4", "GROUND"): "الارض",
        ("fix4", "PROBES"): "مجسات", ("fix4", "LAMP"): "ضو", ("fix4", "CRUMPLE"): "تنضغط",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "CHESS"): "الشطرنج",
        ("reveal", "PUSHING"): "يدفع", ("reveal", "FALL"): "سقوطه", ("reveal", "GENTLY"): "بهدوء",
        ("stat", "MINUTES"): "دقيقتين", ("stat", "DECEMBER"): "ديسمبر",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "PARKS"): "تركن", ("tag", "STICK"): "بعصا", ("tag", "LIGHT"): "وض"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a chess clock"),
                   "stat": [("2 MIN", "MAX HOVER TIME"), ("DEC 1972", "LAST APOLLO LANDING")],
                   "L": {"name": "LUNAR LANDER", "hookc": "NOTHING SLOWS A FALL ON THE MOON", "airc": "THE MOON HAS ALMOST NO AIR",
                         "chutec": "SO A PARACHUTE IS NO USE", "howc": "SO HOW DOES A ROCKET LAND?", "pointc": "THE ROCKET POINTS AT THE GROUND",
                         "firec": "AND FIRES ALL THE WAY DOWN", "fixedc": "BUT ONE FIXED PUSH FAILS", "weakc": "TOO WEAK: IT CRASHES",
                         "strongc": "TOO STRONG: IT CLIMBS AWAY", "throtc": "THE ENGINE GETS A THROTTLE", "gasc": "LIKE A GAS PEDAL",
                         "pushc": "PUSH LESS OR MORE", "compc": "A COMPUTER HELPS FLY IT", "swampc": "BUT COMPUTERS GET SWAMPED",
                         "progc": "A PROGRAMMER REMEMBERS AN ALARM", "restc": "IT RESTARTED ONLY THE IMPORTANT JOBS",
                         "steerc": "LIKE STEERING THE ENGINE", "shutc": "THE ENGINE MUST SHUT OFF", "feetc": "THE MOMENT THE FEET TOUCH",
                         "probec": "LONG PROBES UNDER THE FEET", "lampc": "THEY LIGHT A LAMP", "legsc": "AND THE LEGS CRUMPLE A LITTLE",
                         "rv1": "IT PUSHES AGAINST ITS OWN FALL", "rv2": "SO IT LANDS GENTLY", "tag1": "A MOON LANDER PARKS",
                         "tag2": "WITH A LONG STICK AND A LIGHT",
                         "u_nopush": "NO PUSH UP", "u_air": "ALMOST NO AIR", "u_push": "PUSH", "u_fall": "FALL", "u_weak": "TOO WEAK",
                         "u_strong": "TOO STRONG", "u_off": "OFF", "u_alarm": "ALARM", "u_apollo": "APOLLO 11", "u_comp": "COMPUTER",
                         "u_steer": "STEERING", "u_eng": "ENGINE", "u_next": "NEXT", "u_dec": "DEC", "u_lamp": "LAMP", "u_probe": "PROBE",
                         "u_light": "LIGHT", "u_hover": "HOVER"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: ساعة الشطرنج"),
                      "stat": [("دقيقتين", "أقصى وقت تحويم"), ("1972", "آخر هبوط لأبولو")],
                      "L": {"name": "مركبة هبوط على القمر", "hookc": "ما شي يبطّئ السقوط على القمر", "airc": "الهوا على القمر قليل",
                            "chutec": "فالباراشوت ما ينفع", "howc": "كيف ينزل الصاروخ؟", "pointc": "الصاروخ يوجّه المحرك للأرض",
                            "firec": "ويشغّله طول النزول", "fixedc": "بس دفعة ثابتة ما تنفع", "weakc": "ضعيفة: يتحطم",
                            "strongc": "قوية: يطلع بعيد", "throtc": "المحرك له دواسة", "gasc": "مثل دواسة البنزين",
                            "pushc": "تزيد الدفع أو تقلّله", "compc": "كمبيوتر يساعد في الطيران", "swampc": "بس ممكن ينشغل",
                            "progc": "مبرمج يتذكر إنذار", "restc": "أعاد تشغيل المهم بس", "steerc": "مثل توجيه المحرك",
                            "shutc": "المحرك لازم يوقف", "feetc": "لحظة تلمس الأقدام الأرض", "probec": "مجسّات طويلة تحت الأقدام",
                            "lampc": "تشعل ضوء", "legsc": "والأرجل تنضغط شوي", "rv1": "يدفع ضد سقوطه", "rv2": "فينزل بهدوء",
                            "tag1": "مركبة القمر تركن", "tag2": "بعصا طويلة وضوء",
                            "u_nopush": "ما فيه دفع لفوق", "u_air": "الهوا قليل جدًا", "u_push": "دفع", "u_fall": "سقوط", "u_weak": "ضعيفة",
                            "u_strong": "قوية", "u_off": "إيقاف", "u_alarm": "إنذار", "u_apollo": "أبولو 11", "u_comp": "الكمبيوتر",
                            "u_steer": "التوجيه", "u_eng": "المحرك", "u_next": "الجاي", "u_dec": "ديسمبر", "u_lamp": "ضوء",
                            "u_probe": "مجسّ", "u_light": "ضوء", "u_hover": "تحويم"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "fall1": ("hook", "FALLING", 0.15), "noth1": ("hook", "NOTHING", 0.3), "slow1": ("hook", "SLOW", 0.3),
            "air2": ("break1", "AIR", 0.3), "para2": ("break1", "PARACHUTE", 0.4), "rock2": ("break1", "ROCKET", 0.5),
            "pts3": ("fix1", "POINTS", 0.2), "gnd3": ("fix1", "GROUND", 0.3), "fire3": ("fix1", "FIRES", 0.3), "down3": ("fix1", "DOWN", 0.8),
            "fixd4": ("break2", "FIXED", 0.3), "weak4": ("break2", "WEAK", 0.3), "crash4": ("break2", "CRASHES", 0.4),
            "strong4": ("break2", "STRONG", 0.3), "climb4": ("break2", "CLIMBS", 0.4),
            "thr5": ("fix2", "THROTTLE", 0.3), "gas5": ("fix2", "GAS", 0.4), "push5": ("fix2", "PUSH", 0.5),
            "comp6": ("break3", "COMPUTER", 0.3), "swamp6": ("break3", "SWAMPED", 0.4), "alarm6": ("break3", "ALARM", 0.4),
            "apollo6": ("break3", "APOLLO", 0.5),
            "rest7": ("fix3", "RESTARTED", 0.3), "imp7": ("fix3", "IMPORTANT", 0.4), "steer7": ("fix3", "STEERING", 0.4), "eng7": ("fix3", "ENGINE", 0.6),
            "shut8": ("break4", "SHUT", 0.3), "feet8": ("break4", "FEET", 0.3), "gnd8": ("break4", "GROUND", 0.6),
            "prob9": ("fix4", "PROBES", 0.3), "lamp9": ("fix4", "LAMP", 0.3), "crum9": ("fix4", "CRUMPLE", 0.5),
            "follow": ("cta", "FOLLOW", 0.1), "chess10": ("cta", "CHESS", 0.5),
            "push11": ("reveal", "PUSHING", 0.4), "fall11": ("reveal", "FALL", 0.4), "gent11": ("reveal", "GENTLY", 0.6),
            "min12": ("stat", "MINUTES", 0.3), "dec12": ("stat", "DECEMBER", 0.4),
            "cong13": ("closer", "CONGRATS", 0.16),
            "park14": ("tag", "PARKS", 0.3), "stick14": ("tag", "STICK", 0.4), "light14": ("tag", "LIGHT", 0.5)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["fall1", "noth1", "slow1"], 0.6)
        chain(T, ["air2", "para2", "rock2"], 0.6)
        chain(T, ["pts3", "gnd3", "fire3", "down3"], 0.5)
        chain(T, ["fixd4", "weak4", "crash4", "strong4", "climb4"], 0.5)
        chain(T, ["thr5", "gas5", "push5"], 0.8)
        chain(T, ["comp6", "swamp6", "alarm6", "apollo6"], 0.5)
        chain(T, ["rest7", "imp7", "steer7", "eng7"], 0.5)
        chain(T, ["shut8", "feet8", "gnd8"], 0.5)
        chain(T, ["prob9", "lamp9", "crum9"], 0.8)
        chain(T, ["push11", "fall11", "gent11"], 0.5)
        chain(T, ["park14", "stick14", "light14"], 0.6)
        T["land1"] = min(T["slow1"] + 0.7, s("break1") - 0.3)
        T["fix1end"] = min(T["down3"] + 1.0, s("break2") - 0.5)
        T["fix2end"] = min(T["push5"] + 1.8, s("break3") - 0.5)
        T["fix3end"] = min(T["eng7"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["crum9"] + 1.2, s("cta") - 0.5)
        T["s1"] = max(T["min12"], s("stat") + 0.9)
        T["s2"] = max(T["dec12"], T["s1"] + 1.8)
        for lab, ph, d in (("break2", "thrust", 1), ("break3", "brain", -1), ("break4", "touch", 1), ("cta", "teaser", -1),
                           ("reveal", "moon", 1), ("stat", "stat", -1), ("closer", "moon", 1), ("tag", "tag", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["rock2"], T["fix1end"]), (T["crash4"], T["fix2end"]), (T["alarm6"], T["fix3end"]), (T["gnd8"], T["fix4end"])]
        self.shakes = [(T["rock2"] - 0.1, 0.25, 3), (T["land1"], 0.3, 5), (T["fix1end"], 0.3, 4), (T["crash4"], 0.4, 6), (T["climb4"], 0.3, 4),
                       (T["fix2end"], 0.3, 4), (T["alarm6"], 0.35, 5), (T["fix3end"], 0.3, 4), (T["gnd8"], 0.4, 6), (T["fix4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ the sky and the ground every Moon picture shares
    def _sky(self, c, t, earth=True):
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, ["#04061A", "#0B1130", "#131B40"], [0.0, 0.7, 1.0], 0.96))
        rng = random.Random(11)
        for i in range(30):
            x_, y_, r_ = rng.uniform(70, 1010), rng.uniform(575, 1060), rng.uniform(1.3, 3.0)
            c.drawCircle(x_, y_, r_, P("#E2E8F0", 0.35 + 0.45 * (0.5 + 0.5 * math.sin(t * rng.uniform(0.8, 2.2) + i))))
        if earth:
            earth_icon(c, 150.0, 690.0, 40.0, 1.0)
        c.restore()

    # ------------------------------------------------------------------ set: moon (hook, break1, fix1, reveal, closer)
    def draw_moon(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "fix1", "reveal", "closer"))
        self._sky(c, t)
        self._clip(c)
        moon_ground(c, GY, 1.0, seed=4)
        first = ph in ("hook", "reveal", "closer")
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "hook":
            self._moon_hook(c, t, a, kk)
        elif ph == "break1":
            self._moon_break1(c, t, a, kk)
        elif ph == "fix1":
            self._moon_fix1(c, t, a, kk)
        elif ph == "reveal":
            self._moon_reveal(c, t, k, a, kk)
        else:
            self._moon_closer(c, t, k, a)
        self._end(c)

    def _moon_hook(self, c, t, a, kk):
        T = self.T
        kf_ = clamp(kk("fall1", 0.45))
        if kf_ > 0.02:
            u = e_in(prog(t, T["fall1"] + 0.15, T["land1"]))
            by = lerp(700.0, GY + 2.0, u)
            if 0.12 < u < 0.97:
                speed_lines(c, CRX, by - 128.0, 170.0 * u, a)
            crate_icon(c, CRX, by, 1.1 * kf_, a * clamp(kf_ * 1.5), lerp(-12.0, 0.0, u))
            dust_puff(c, CRX, GY, prog(t, T["land1"], T["land1"] + 0.8), a)
        kn = clamp(kk("noth1", 0.4))
        if kn > 0.02:
            arrow(c, 860.0, 1010.0, 860.0, 1010.0 - 150.0 * kn, "#94A3B8", 0.9 * a * clamp(kn), w=10, head=30)
            xmark(c, 860.0, 935.0, kn, a, size=70, lw=20)
            self.say(c, "u_nopush", 860.0, 1055.0, 30, "#E2E8F0", a=clamp(kn * 1.5) * a)

    def _moon_break1(self, c, t, a, kk):
        T, s = self.T, self.tl.s
        ly = 962.0 + 6.0 * math.sin(t * 2.0)
        kc = 1.0 - e_out(prog(t, s("break1"), s("break1") + 0.5))
        if kc > 0.02:
            crate_icon(c, CRX, GY + 2.0, 1.1 * kc, kc, 0.0)
        kl = clamp(e_back(prog(t, s("break1") - 0.1, s("break1") + 0.4)))
        lander_g(c, LX, ly, LS * kl, clamp(kl * 1.5), t)
        ka = clamp(kk("air2", 0.4))
        if ka > 0.02:
            air_dots(c, 100.0, 790.0, 400.0, 1010.0, clamp(ka * 1.5), t)
            self.say(c, "u_air", 250.0, 1052.0, 32, "#93C5FD", a=clamp(ka * 1.5))
        kp = clamp(kk("para2", 0.45))
        if kp > 0.02:
            parachute_icon(c, LX, ly - 205.0, 0.58 * kp, clamp(kp * 1.5))
            xmark(c, LX, ly - 205.0 - 84.0, kp, 1.0, size=92, lw=22)
        self.q(c, t, T["rock2"], 800.0, 830.0, 150)

    def _moon_fix1(self, c, t, a, kk):
        T, s = self.T, self.tl.s
        ly = kf(t, [(s("fix1"), 962.0), (s("break2") - 0.3, 1005.0, e_lin)])
        kpar = 1.0 - e_out(prog(t, s("fix1"), s("fix1") + 0.4))
        if kpar > 0.02:
            parachute_icon(c, LX, ly - 205.0, 0.58 * kpar, kpar)
            xmark(c, LX, ly - 205.0 - 84.0, kpar, 1.0, size=92, lw=22)
        kd = clamp(kk("pts3", 0.4))
        kg = clamp(kk("gnd3", 0.45))
        fire = e_out(prog(t, T["fire3"] - 0.05, T["fire3"] + 0.45))
        if kg > 0.02:
            c.drawOval(R(LX - 84, GY - 12, 168, 24), P(GOLD, 0.95 * clamp(kg), stroke=5))
            rings(c, LX, GY, t, T["gnd3"], r0=20, r1=120, col=GOLD, a=0.8, period=1.2, n=2, w=4, on=1.0 - fire, sx=1.0, sy=0.2)
        if kd > 0.02 and fire < 0.98:
            dotted_line(c, LX, ly - 20.0, GY - 14.0, GOLD, clamp(kd * 1.5) * (1.0 - fire))
        lander_g(c, LX, ly, LS, 1.0, t, flame=0.95 * fire)
        if fire > 0.6:
            dust_blow(c, LX, GY, t, T["fire3"] + 0.4, clamp(fire))

    def _moon_reveal(self, c, t, k, a, kk):
        T, s = self.T, self.tl.s
        tl_ = T["gent11"] + 0.8
        ly = kf(t, [(s("reveal"), 640.0), (tl_, GY + 4.0, e_out)])
        fl = 0.9 * (1.0 - prog(t, tl_ - 0.6, tl_))
        lamp = clamp(prog(t, tl_ - 0.05, tl_ + 0.25))
        dust_puff(c, LX, GY, prog(t, tl_ - 0.1, tl_ + 0.9), a, spread=1.5)
        if fl > 0.3:
            dust_blow(c, LX, GY, t, tl_ - 1.3, clamp(fl) * a)
        lander_g(c, LX, ly, LS * clamp(k), a, t, flame=clamp(fl) * clamp(k), lamp=lamp, crumple=0.3 * lamp)
        kpu = clamp(kk("push11", 0.4))
        if kpu > 0.02:
            arrow(c, 820.0, ly - 20.0, 820.0, ly - 20.0 - 150.0 * kpu, ORG, a * clamp(kpu * 1.5), w=16, head=42)
            self.say(c, "u_push", 820.0, ly - 205.0, 34, ORG, a=clamp(kpu * 1.5) * a)
        kfa = clamp(kk("fall11", 0.4))
        if kfa > 0.02:
            arrow(c, 260.0, ly - 270.0, 260.0, ly - 270.0 + 150.0 * kfa, CYAN, a * clamp(kfa * 1.5), w=16, head=42)
            self.say(c, "u_fall", 260.0, ly - 290.0, 34, CYAN, a=clamp(kfa * 1.5) * a)
        kg = clamp(kk("gent11", 0.4))
        if kg > 0.02 and t > T["gent11"]:
            check_mark(c, 800.0, GY - 250.0, kg, 1.0, size=36, lw=15)

    def _moon_closer(self, c, t, k, a):
        lander_g(c, 540.0, GY + 4.0, 1.2 * clamp(k), a, t, lamp=1.0, crumple=0.25)
        for dx, dy, ss_, ph_ in ((-400, -300, 1.0, 0.0), (390, -330, 0.8, 1.7), (-360, 20, 0.7, 3.1), (400, 0, 0.9, 2.2)):
            star4(c, 540 + dx, 900 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_moon(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("airc", s("break1") + 0.1, CYAN, 46), ("chutec", T["para2"] - 0.3, ORG, 46), ("howc", T["rock2"] - 0.3, WARN, 46)],
                     s("fix1") - 0.1)
            self.badge("alert", T["rock2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["rock2"] + 0.1, 1.0)
        elif ph == "fix1":
            self.seq([("pointc", s("fix1") + 0.1, CYAN, 44), ("firec", T["fire3"] - 0.3, GOOD, 46)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["gent11"] - 0.3, GOLD, 46)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: thrust (break2: the same push, one lander falls and one climbs; fix2: a gas pedal)
    def draw_thrust(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._sky(c, t, earth=False)
        self._clip(c)
        moon_ground(c, GY, 1.0, seed=6)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break2":
            self._thrust_break(c, t, k, a, kk)
        else:
            self._thrust_fix(c, t, a, kk)
        self._end(c)

    def _thrust_break(self, c, t, k, a, kk):
        T = self.T
        xl, xr, s2 = 290.0, 770.0, 0.75
        bob = 6.0 * math.sin(t * 2.2)
        fl_l = lerp(0.5, 0.18, e_out(prog(t, T["weak4"] - 0.1, T["weak4"] + 0.35)))
        fl_r = lerp(0.5, 1.0, e_out(prog(t, T["strong4"] - 0.1, T["strong4"] + 0.35)))
        uf = e_in(prog(t, T["weak4"], T["crash4"]))
        crash = e_out(prog(t, T["crash4"], T["crash4"] + 0.3))
        yl = lerp(900.0 + bob, GY + 4.0, uf)
        ur = e_in(prog(t, T["climb4"] - 0.1, T["climb4"] + 1.2))
        yr = lerp(900.0 + bob, 380.0, ur)
        dust_puff(c, xl, GY, prog(t, T["crash4"], T["crash4"] + 0.8), a)
        lander_g(c, xl, yl, s2 * clamp(k), a, t, flame=fl_l * (1.0 - crash) * clamp(k), tilt=13.0 * crash, crumple=crash)
        lander_g(c, xr, yr, s2 * clamp(k), a, t, flame=fl_r * clamp(k))
        kw_ = clamp(kk("weak4", 0.4))
        if kw_ > 0.02:
            self.say(c, "u_weak", xl, 700.0, 38, WARN, a=clamp(kw_ * 1.5))
        if crash > 0.02:
            xmark(c, xl, 800.0, crash, 1.0, size=76, lw=22)
        ks = clamp(kk("strong4", 0.4))
        if ks > 0.02:
            self.say(c, "u_strong", xr, 1052.0, 38, ORG, a=clamp(ks * 1.5))
        if ur > 0.02:
            arrow(c, 930.0, 1010.0, 930.0, 1010.0 - 170.0 * clamp(ur * 3), ORG, 0.9 * (1.0 - 0.7 * ur), w=14, head=40)

    def _thrust_fix(self, c, t, a, kk):
        T = self.T
        thr = kf(t, [(T["thr5"], 0.45), (T["gas5"] - 0.15, 0.45), (T["gas5"] + 0.55, 1.0, e_out), (T["push5"] - 0.15, 1.0),
                     (T["push5"] + 0.6, 0.15, e_io), (T["push5"] + 1.5, 0.8, e_io), (T["push5"] + 2.3, 0.5, e_io)])
        kp = clamp(kk("thr5", 0.45))
        gas_pedal(c, 250.0, GY + 24.0, 0.9 * kp, a * clamp(kp * 1.5), thr)
        ly = lerp(1000.0, 780.0, thr) + 4.0 * math.sin(t * 2.0)
        lander_g(c, 650.0, ly, 0.85 * kp, a * clamp(kp * 1.5), t, flame=(0.12 + 0.88 * thr) * clamp(kp))
        thrust_bar(c, 930.0, 745.0, 1085.0, thr, a * clamp(kp * 1.5), ORG)
        self.say(c, "u_push", 930.0, 715.0, 32, ORG, a=clamp(kp * 1.5) * a)

    def ui_thrust(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("fixedc", s("break2") + 0.1, CYAN, 46), ("weakc", T["weak4"] - 0.3, WARN, 46), ("strongc", T["strong4"] - 0.3, ORG, 46)],
                     s("fix2") - 0.1)
            self.badge("alert", T["crash4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["crash4"] + 0.1, 1.0)
        else:
            self.seq([("throtc", s("fix2") + 0.1, CYAN, 46), ("gasc", T["gas5"] - 0.3, GOLD, 46), ("pushc", T["push5"] - 0.3, GOOD, 46)],
                     s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: brain (break3: a chip and a job list that fills up; fix3: only the important jobs)
    CHIPX, CHIPY = 250.0, 910.0
    WX0, WY0, WW = 470.0, 735.0, 490.0
    ROWS = ("#38BDF8", "#F472B6", "#A78BFA", "#FBBF24", "#34D399", "#FB923C")

    def draw_brain(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=("#1E2A4A", "#121A36"))
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break3":
            self._brain_break(c, t, a, kk)
        else:
            self._brain_fix(c, t, a, kk)
        self._end(c)

    def _window(self, c, a, hdr_col):
        x0, y0, w_ = self.WX0, self.WY0, self.WW
        c.drawRRect(rr(x0 - 20, y0 - 56, w_ + 40, 56 + 6 * 60 + 14, 20), P("#0B1220", 0.8 * a))
        c.drawRRect(rr(x0 - 20, y0 - 56, w_ + 40, 56 + 6 * 60 + 14, 20), P("#64748B", 0.8 * a, stroke=3))
        c.drawRRect(rr(x0, y0 - 40, w_, 20, 10), P("#1E293B", a))
        return hdr_col

    def _brain_break(self, c, t, a, kk):
        T = self.T
        x0, y0, w_ = self.WX0, self.WY0, self.WW
        kc = clamp(kk("comp6", 0.45))
        sw = e_out(prog(t, T["swamp6"] - 0.1, T["swamp6"] + 1.0))
        ka = clamp(kk("alarm6", 0.4))
        pulse = 0.5 + 0.5 * math.sin(t * 9.0)
        glow = ka * (0.55 + 0.45 * pulse)
        jx = 5.0 * math.sin(t * 40.0) * ka
        chip_icon(c, self.CHIPX + jx, self.CHIPY, kc, a * clamp(kc * 1.5), glow=glow, t=t)
        if kc > 0.5:
            self.say(c, "u_comp", self.CHIPX, 1118.0, 32, "#E2E8F0", a=clamp(kc * 1.5) * a)
        # the job list: two jobs at first, then many more and every bar full
        self._window(c, a * clamp(kc * 1.5), None)
        fill_bar = 0.25 + 0.75 * sw
        c.drawRRect(rr(x0, y0 - 40, w_ * fill_bar, 20, 10), P(mix(GL, RL, sw), a * clamp(kc * 1.5)))
        for i, col in enumerate(self.ROWS):
            t_i = T["comp6"] + 0.2 + 0.2 * i if i < 2 else T["swamp6"] + 0.12 * (i - 2)
            ki = clamp(e_back(prog(t, t_i, t_i + 0.4)))
            if ki <= 0.02:
                continue
            fill = lerp(0.35 + 0.1 * math.sin(t * 3 + i), 1.0, sw)
            job_row(c, x0 + jx, y0 + 60 * i, w_ * ki, col, fill, a * clamp(ki * 1.5))
        if ka > 0.02:                                                       # the alarm lamp on top of the chip
            bx, by = self.CHIPX, self.CHIPY - 160.0
            c.drawRRect(rr(bx - 34, by + 2, 68, 18, 6), P("#475569", a))
            c.drawCircle(bx, by - 10, 30 * ka, P(mix("#7F1D1D", "#FCA5A5", pulse), a))
            c.drawCircle(bx, by - 10, 30 * ka, P("#0B1220", 0.8 * a, stroke=4))
            add_glow(c, bx, by - 10, 150 * ka, RL, 0.7 * glow * a)
            for j in range(-2, 3):
                an = math.radians(j * 32)
                c.drawLine(bx + 48 * math.sin(an), by - 10 - 48 * math.cos(an), bx + 74 * math.sin(an), by - 10 - 74 * math.cos(an),
                           P("#FCA5A5", a * pulse, stroke=6, cap="round"))
            self.say(c, "u_alarm", bx, by - 100.0, 34, WARN, a=clamp(ka * 1.5) * a)
        kp = clamp(kk("apollo6", 0.45))
        if kp > 0.02:
            ia = clamp(kp * 1.5) * a
            c.drawRRect(rr(715 - 140, 1118, 280, 58, 29), P("#0B1220", 0.9 * ia))
            c.drawRRect(rr(715 - 140, 1118, 280, 58, 29), P(GOLD, ia, stroke=4))
            self.say(c, "u_apollo", 715.0, 1160.0, 34, GOLD, a=ia)

    def _brain_fix(self, c, t, a, kk):
        T = self.T
        x0, y0, w_ = self.WX0, self.WY0, self.WW
        kr = clamp(kk("rest7", 0.45))
        out = e_in(prog(t, T["rest7"] + 0.2, T["rest7"] + 1.0))
        okk = clamp(kk("imp7", 0.4))
        back = 1.0 - prog(t, T["rest7"], T["rest7"] + 0.8)
        chip_icon(c, self.CHIPX, self.CHIPY, 1.0, a, glow=0.8 * back * (0.5 + 0.5 * math.sin(t * 9.0)), t=t)
        self.say(c, "u_comp", self.CHIPX, 1118.0, 32, "#E2E8F0", a=a)
        if kr > 0.02 and t < T["fix3end"] + 0.4:
            restart_arrow(c, self.CHIPX, self.CHIPY, 158.0 * clamp(kr), a * clamp(kr * 1.5), ang=t * 220.0, col=GL, w=14)
        self._window(c, a, None)
        sw = back
        c.drawRRect(rr(x0, y0 - 40, w_ * (0.25 + 0.75 * sw), 20, 10), P(mix(GL, RL, sw), a))
        for i, col in enumerate(self.ROWS):
            if i < 2:
                job_row(c, x0, y0 + 60 * i, w_, col, 0.62 + 0.38 * prog(t, T["rest7"] + 0.4, T["rest7"] + 1.4), a, ok=okk)
            else:
                ko = 1.0 - out
                if ko > 0.02:
                    job_row(c, x0 + 320.0 * out, y0 + 60 * i, w_, col, 1.0, a * ko)
        ks = clamp(kk("steer7", 0.4))
        if ks > 0.02:
            self.say(c, "u_steer", x0 + 22, y0 + 34, 28, "#0B1220", align="left", a=clamp(ks * 1.5) * a)
            check_mark(c, x0 + w_ + 6, y0 + 8, ks, 1.0, size=22, lw=10)
        ke = clamp(kk("eng7", 0.45))
        if ke > 0.02:
            self.say(c, "u_eng", x0 + 22, y0 + 94, 28, "#0B1220", align="left", a=clamp(ke * 1.5) * a)
            flame_icon(c, x0 + w_ - 36, y0 + 106, 0.3 * clamp(ke), a * clamp(ke * 1.5), t)
            check_mark(c, x0 + w_ + 6, y0 + 68, ke, 1.0, size=22, lw=10)

    def ui_brain(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("compc", s("break3") + 0.1, CYAN, 46), ("swampc", T["swamp6"] - 0.3, ORG, 46), ("progc", T["alarm6"] - 0.5, WARN, 44)],
                     s("fix3") - 0.1)
            self.badge("alert", T["alarm6"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["alarm6"], 1.0)
        else:
            self.seq([("restc", s("fix3") + 0.1, CYAN, 42), ("steerc", T["steer7"] - 0.3, GOOD, 46)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: touch (break4: the engine still burning at touchdown; fix4: probes, a lamp, legs)
    def draw_touch(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._sky(c, t, earth=False)
        self._clip(c)
        moon_ground(c, GY, 1.0, seed=8)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        if ph == "break4":
            self._touch_break(c, t, k, a, kk)
        else:
            self._touch_fix(c, t, a, kk)
        self._end(c)

    def _touch_break(self, c, t, k, a, kk):
        T, s = self.T, self.tl.s
        tx, s4 = 540.0, 0.85
        ly = lerp(740.0, GY + 4.0, e_lin(prog(t, s("break4") + 0.2, T["gnd8"])))
        fl = 0.85 * clamp(k)
        down = t >= T["gnd8"]
        lander_g(c, tx, ly, s4 * clamp(k), a, t, flame=fl, crumple=0.0)
        kf_ = clamp(kk("feet8", 0.4))
        if kf_ > 0.02:
            for sg in (-1, 1):
                touch_burst(c, tx + sg * 128.0 * s4, ly - 6.0, t, clamp(kf_) * a)
        ks = clamp(kk("shut8", 0.4))
        if ks > 0.02:
            power_icon(c, 210.0, 830.0, 62.0 * ks, a * clamp(ks * 1.5))
            self.say(c, "u_off", 210.0, 940.0, 32, WARN, a=clamp(ks * 1.5) * a)
        if down:
            dust_blow(c, tx, GY, t, T["gnd8"], a, spread=1.1)
            self.q(c, t, T["gnd8"] + 0.05, 830.0, 800.0, 150)

    def _touch_fix(self, c, t, a, kk):
        T, s = self.T, self.tl.s
        tx, s4 = 540.0, 0.85
        ly = kf(t, [(s("fix4"), 740.0), (T["lamp9"], GY - 56.0, e_lin), (T["crum9"] - 0.1, GY + 4.0, e_out)])
        grow = e_out(prog(t, T["prob9"] - 0.1, T["prob9"] + 0.5))
        pr = min(grow, clamp((GY - ly - 5.1) / 51.0))
        fl = 0.85 * (1.0 - prog(t, T["lamp9"], T["lamp9"] + 0.25))
        lp = clamp(prog(t, T["lamp9"], T["lamp9"] + 0.2))
        cr = kf(t, [(T["crum9"] - 0.25, 0.0), (T["crum9"] + 0.1, 0.9, e_out), (T["crum9"] + 0.8, 0.3, e_io)])
        lander_g(c, tx, ly, s4, 1.0, t, flame=fl, probe=pr, lamp=lp, crumple=cr)
        kpr = clamp(kk("prob9", 0.4))
        if kpr > 0.02 and t < T["lamp9"] + 0.6:
            arrow(c, tx + 236.0, ly + 30.0, tx + 124.0, ly + 30.0, GOLD, 0.9 * clamp(kpr * 1.5), w=7, head=20)
            self.say(c, "u_probe", tx + 310.0, ly + 42.0, 30, GOLD, a=clamp(kpr * 1.5))
        kl_ = clamp(kk("lamp9", 0.4))
        if kl_ > 0.02:
            rings(c, tx + 29.0, ly - 163.0, t, T["lamp9"], r0=14, r1=80, col="#FDE047", a=0.9, period=1.0, n=2, w=5, on=1.0 - prog(t, T["lamp9"] + 1.4, T["lamp9"] + 1.8))
            self.say(c, "u_lamp", tx + 190.0, ly - 200.0, 32, "#FDE047", a=clamp(kl_ * 1.5))
        if t > T["crum9"] - 0.1:
            dust_puff(c, tx, GY, prog(t, T["crum9"] - 0.05, T["crum9"] + 0.8), 1.0, spread=0.8)

    def ui_touch(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("shutc", s("break4") + 0.1, CYAN, 46), ("feetc", T["feet8"] - 0.3, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["gnd8"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["gnd8"], 1.0)
        else:
            self.seq([("probec", s("fix4") + 0.1, CYAN, 46), ("lampc", T["lamp9"] - 0.3, GOLD, 46), ("legsc", T["crum9"] - 0.5, GOOD, 44)],
                     s("cta") - 0.1)
            self.badge("check", T["fix4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (the chess clock is next)
    def draw_teaser(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["chess10"] - 0.1, T["chess10"] + 0.35)
        c.drawRect(R(50, 1085, 980, 130), lin_paint(0, 1085, 0, 1200, ["#7C5A3A", "#3F2B1B"], None, a))
        c.drawLine(50, 1087, 1030, 1087, P("#D6B48A", 0.9 * a, stroke=4))
        press = 0.0
        if t > T["chess10"]:
            press = 1.0 if int((t - T["chess10"]) / 0.6) % 2 == 0 else -1.0
        pawn_icon(c, 215.0, 1088.0, 1.05 * clamp(k), a, "#F8FAFC")
        pawn_icon(c, 865.0, 1088.0, 1.05 * clamp(k), a, "#334155")
        chess_clock_icon(c, 540.0, 1090.0, 1.45 * clamp(k), a, press=press, t=t)
        for i in range(3):
            u = prog(t, T["chess10"] - 0.1 + 0.28 * i, T["chess10"] + 0.9 + 0.28 * i)
            if 0.0 < u < 1.0:
                c.drawCircle(540, 900, lerp(120, 440, e_out(u)), P("#FDE68A", 0.7 * (1 - u), stroke=6))
        self.say(c, "u_next", 540, 1168, 44, GOLD, a=clamp(g * 1.5))
        self._end(c)

    # ------------------------------------------------------------------ set: stat (a hover timer and a calendar page)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        mx = (lambda x: W - x) if self.rtl else (lambda x: x)
        kk = lambda key, d=0.45: e_back(prog(t, T[key] - 0.1, T[key] + d))
        kh = clamp(kk("min12"))
        if kh > 0.02:
            cx, cy, r = mx(300.0), 880.0, 130.0 * kh
            c.drawCircle(cx, cy, r, P("#0B1220", 0.55 * a))
            c.drawCircle(cx, cy, r, P("#334155", a, stroke=14))
            frac = 1.0 - 0.85 * e_io(prog(t, T["min12"], T["min12"] + 3.2))
            c.drawArc(R(cx - r, cy - r, 2 * r, 2 * r), -90.0, 360.0 * frac, False, P(CYAN, a, stroke=14, cap="round"))
            lander_icon(c, cx, cy + 58.0 * kh, 0.42 * kh, a, t, flame=0.35 * kh)
        kd = clamp(kk("dec12"))
        if kd > 0.02:
            c.save()
            c.translate(mx(780.0), 830.0)
            c.scale(kd, kd)
            c.drawRRect(rr(-110, -120, 220, 240, 18), P("#0B1220", 0.5 * a))
            c.drawRRect(rr(-106, -116, 212, 232, 18), P("#F8FAFC", a))
            c.drawRRect(rr(-106, -116, 212, 60, 18), P("#EF4444", a))
            c.drawRect(R(-106, -82, 212, 26), P("#EF4444", a))
            self.say(c, "u_dec", 0, -70, 34, "#FFFFFF", a=a)
            text(c, "1972", 0, 52, 80, "#0B1220", "Poppins-Black", a=a)
            c.restore()
        self._end(c)

    # ------------------------------------------------------------------ set: tag (parked on its long probes beside a parking sign, lamp lit)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._sky(c, t)
        self._clip(c)
        moon_ground(c, GY, 1.0, seed=3)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: e_back(prog(t, T[key] - 0.1, T[key] + d))
        kp = clamp(kk("park14", 0.45))
        pr = e_out(prog(t, T["stick14"] - 0.1, T["stick14"] + 0.6))
        lp = clamp(prog(t, T["light14"] - 0.05, T["light14"] + 0.25))
        lx = 450.0
        ly = (GY + 4.0) - 51.0 * pr
        lander_g(c, lx, ly, 1.0 * clamp(k), a, t, probe=pr, lamp=lp, crumple=0.25)
        parking_sign(c, 850.0, GY + 6.0, 0.8 * kp, a * clamp(kp * 1.5))
        ks = clamp(kk("stick14", 0.45))
        if ks > 0.02:
            arrow(c, lx - 250.0, GY - 60.0, lx - 134.0, GY - 18.0, GOLD, 0.9 * clamp(ks * 1.5), w=8, head=22)
            self.say(c, "u_probe", lx - 250.0, GY - 82.0, 30, GOLD, a=clamp(ks * 1.5))
        kl_ = clamp(kk("light14", 0.45))
        if kl_ > 0.02:
            rings(c, lx + 34.0, ly - 192.0, t, T["light14"], r0=14, r1=90, col="#FDE047", a=0.9, period=1.0, n=2, w=5)
            for j in range(-2, 3):
                an = math.radians(j * 30)
                c.drawLine(lx + 34.0 + 56 * math.sin(an), ly - 192.0 - 56 * math.cos(an), lx + 34.0 + 84 * math.sin(an),
                           ly - 192.0 - 84 * math.cos(an), P("#FDE047", 0.9 * clamp(kl_), stroke=6, cap="round"))
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 46), ("tag2", T["stick14"] - 0.3, CYAN, 46)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 310), -10), (0.1, sfx.pop(311), -6), (T["fall1"], sfx.whoosh(0.9, False, 312), -8),
              (T["noth1"], sfx.pop(313), -6), (T["noth1"] + 0.1, sfx.womp(), -12), (T["land1"], sfx.thud(0.3), -6)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 314), -6), (T["air2"], sfx.pop(315), -6), (T["para2"], sfx.pop(316), -6),
               (T["para2"] + 0.1, sfx.womp(), -10), (T["rock2"], sfx.pop(317), -6), (T["rock2"] + 0.1, sfx.alarm(2, 900.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 318), -6), (T["pts3"], sfx.pop(319), -6), (T["gnd3"], sfx.click(320), -6),
               (T["fire3"], sfx.sizzle(0.9), -8), (T["down3"], sfx.pop(321), -6), (T["fix1end"], sfx.ding(), -8),
               (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 322), -6), (T["fixd4"], sfx.pop(323), -6), (T["weak4"], sfx.pop(324), -6),
               (T["crash4"], sfx.thud(0.35), -4), (T["crash4"] + 0.1, sfx.womp(), -10), (T["strong4"], sfx.pop(325), -6),
               (T["strong4"] + 0.1, sfx.sizzle(0.9), -8), (T["climb4"], sfx.whoosh(1.0, True, 326), -6), (T["climb4"] + 0.2, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 327), -6), (T["thr5"], sfx.pop(328), -6), (T["gas5"], sfx.sizzle(0.8), -8),
               (T["push5"], sfx.pop(329), -6), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 330), -6), (T["comp6"], sfx.pop(331), -6), (T["swamp6"], sfx.buzz(0.5), -10),
               (T["alarm6"], sfx.alarm(4, 880.0), -10), (T["apollo6"], sfx.pop(332), -6)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 333), -6), (T["rest7"], sfx.whirr(0.8), -10), (T["imp7"], sfx.pop(334), -6),
               (T["steer7"], sfx.click(335), -6), (T["eng7"], sfx.click(336), -6), (T["fix3end"], sfx.ding(), -8),
               (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 337), -6), (T["shut8"], sfx.pop(338), -6), (T["feet8"], sfx.pop(339), -6),
               (T["gnd8"], sfx.thud(0.3), -6), (T["gnd8"] + 0.1, sfx.womp(), -10), (T["gnd8"] + 0.25, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 340), -6), (T["prob9"], sfx.pop(341), -6), (T["lamp9"], sfx.ding(), -6),
               (T["crum9"], sfx.thud(0.25), -10), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(342), 0), (T["follow"] - 0.15, sfx.pop(343), -4), (T["chess10"], sfx.click(344), -6),
               (T["chess10"] + 0.6, sfx.click(345), -8), (T["chess10"] + 1.2, sfx.click(346), -8),
               (T["chess10"] + 0.1, sfx.sparkle(0.8, 8, 347), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 348), -6), (T["push11"], sfx.pop(349), -6), (T["fall11"], sfx.pop(350), -6),
               (T["gent11"] + 0.8, sfx.thud(0.2), -12), (T["gent11"] + 0.9, sfx.chime(), -6)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 351), -6), (T["s1"], sfx.pop(352), -3), (T["s2"], sfx.pop(353), -3)]
        ev += [(T["cong2"], sfx.pop(354), -2), (T["cong2"], sfx.sparkle(1.4, 18, 355), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 356), -6), (T["park14"], sfx.pop(357), -6), (T["stick14"], sfx.pop(358), -6),
               (T["light14"], sfx.sparkle(0.9, 8, 359), -6), (T["light14"] + 0.15, sfx.ding(), -8)]
        return ev


NAME = "moonlander"
EPISODE = LunarLander
