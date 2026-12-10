"""Episode 186 - the engine valve (STYLE v4, look 3).  An engine breathes through two little plugs that open on cue: the burning chamber gets two
plugs in its roof, called valves, and each one fits its seat so it seals tight; but who lifts a plug at exactly the right moment?  A spinning
shaft has egg-shaped bumps, called cams, and as a bump rolls around it presses a plug open; but a bump can only push, so a coiled spring pushes
the plug shut the moment the bump rolls away; and the engine takes one breath for every two turns of its main shaft, the crank, so a belt, a
chain or gears turn the cam shaft at half that speed and keep it in step.  In one full breath the crank turns twice and the cam shaft once.
Made-up pictures only: no engine brand, no car maker, no logo.

Sets: front (hook: a cut-open cylinder breathes through its two plugs; reveal: valve + cam + spring + the crank; closer: the valve with its cam
and spring), chamber (break1: a door in a solid roof opens, shuts, opens; fix1: two plugs in the roof, one zoomed into its seat), cam (break2:
a plug and a "?" where the cam will be; fix2: the cam on its shaft presses the plug open), spring (break3: the bump pushes the plug open and it
stays open; fix3: a coil spring pushes it shut), half (break4: the crank turns twice for one breath; fix4: a belt turns a big cam pulley at half
the speed), teaser (cta: a shop's anti-theft gate beeps), stat (two turns of the crank, one turn of the cam shaft), tag (a family holds its
breath before the photo).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from b5util import *  # noqa: F401,F403
from b6util import *  # noqa: F401,F403
from b7util import *  # noqa: F401,F403
from b8util import *  # noqa: F401,F403
from b9util import *  # noqa: F401,F403
from plasmaball import xmark, alert_tri  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401
from shampoo import star4  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
ORG, GL, RL = "#FB923C", "#34D399", "#EF4444"
WALL = ("#1E2A4A", "#121A36")
R0, R1 = 44.0, 84.0               # the cam: the radius of its round part and of its bump tip
YC = -284.0                       # the cam shaft, above the valve (local, before scaling)
AX, AVY = 540.0, 975.0            # where the valve assembly stands in the cam / spring sets


def d_cam(ang):
    """How far (px) a cam turned `ang` degrees pushes the plug down."""
    return cam_low(ang, R0, R1) - R0


def engine_state(ph):
    """The four strokes of the cut-open cylinder (ph counts 0..4): breathe in, squeeze, burn, breathe out."""
    ph = ph % 4.0

    def bump(u):
        return clamp(min(u, 1.0 - u) * 5.0)

    if ph < 1.0:
        u = ph
        return dict(piston=e_io(u), v_in=bump(u), v_ex=0.0, fill="#7DD3FC", fill_k=0.25 + 0.3 * u, burn=0.0, flow_in=bump(u), flow_out=0.0)
    if ph < 2.0:
        u = ph - 1.0
        return dict(piston=1.0 - e_io(u), v_in=0.0, v_ex=0.0, fill="#7DD3FC", fill_k=0.55 + 0.25 * u, burn=0.0, flow_in=0.0, flow_out=0.0)
    if ph < 3.0:
        u = ph - 2.0
        return dict(piston=e_io(u), v_in=0.0, v_ex=0.0, fill="#FB923C", fill_k=0.6 * (1.0 - u), burn=clamp(1.0 - u * 1.3), flow_in=0.0, flow_out=0.0)
    u = ph - 3.0
    return dict(piston=1.0 - e_io(u), v_in=0.0, v_ex=bump(u), fill="#9CA3AF", fill_k=0.5 * (1.0 - 0.5 * u), burn=0.0, flow_in=0.0, flow_out=bump(u))


def dashed_line(c, x0, y0, x1, y1, col, a=1.0, w=6.0, on=14.0, off=10.0, ph=0.0):
    p = P(col, a, stroke=w)
    p.setPathEffect(skia.DashPathEffect.Make([on, off], ph))
    c.drawLine(x0, y0, x1, y1, p)


def valve_asm(c, x, vy, sc, a, ang=0.0, d=0.0, spring=0.0, cam=0.0, glow=0.0, hub=0.0, lobe=0.0):
    """One valve with the chamber under it; optionally its coil spring (spring 0..1) and the cam on its shaft above it (cam 0..1).
    (x, vy) = the middle of the seat opening, sc = the size, ang = the cam angle in degrees, d = how far the plug is pushed open (0..40 px);
    glow = a gold glow on the cap, hub / lobe = gold rings round the shaft and round the bump tip."""
    if a <= 0.01 or sc <= 0.01:
        return
    c.save()
    c.translate(x, vy)
    c.scale(sc, sc)
    c.drawRRect(rr(-176, 20, 352, 170, 14), P("#0B1220", 0.92 * a))
    c.drawRRect(rr(-176, 20, 352, 170, 14), P("#64748B", 0.9 * a, stroke=4))
    c.drawRect(R(-44, -44, 88, 66), P("#0B1220", 0.95 * a))
    for sg in (-1, 1):
        x0_ = 44 if sg > 0 else -176
        c.drawRRect(rr(x0_, -44, 132, 66, 8), lin_paint(0, -44, 0, 22, ["#94A3B8", "#475569"], None, a))
        c.drawRRect(rr(x0_, -44, 132, 66, 8), P(INK9, 0.85 * a, stroke=4))
    if spring > 0.01:
        c.drawRRect(rr(-56, -54, 112, 12, 5), P("#CBD5E1", a * clamp(spring * 1.5)))
        c.drawRRect(rr(-56, -54, 112, 12, 5), P(INK9, 0.8 * a * clamp(spring * 1.5), stroke=3))
        coil_v(c, 0, -52, -190 + d, 78, 5, a * clamp(spring * 1.5), "#E2E8F0", 9)
    valve_icon(c, 0, 0, 1.0, a, lift=d / 54.0, seat=True, cap=True)
    if spring > 0.01:
        c.drawRRect(rr(-36, -204 + d, 72, 14, 5), P("#E2E8F0", a * clamp(spring * 1.5)))
        c.drawRRect(rr(-36, -204 + d, 72, 14, 5), P(INK9, 0.8 * a * clamp(spring * 1.5), stroke=3))
    if glow > 0.01:
        add_glow(c, 0, -233 + d, 90, "#FDE68A", 0.6 * glow * a)
    if cam > 0.01:
        cam_icon(c, 0, YC, ang, a * clamp(cam * 1.5), clamp(cam), r0=R0, r1=R1)
        if hub > 0.01:
            c.drawCircle(0, YC, 26, P(GOLD, 0.95 * hub * a, stroke=7))
            add_glow(c, 0, YC, 70, "#FDE68A", 0.4 * hub * a)
        if lobe > 0.01:
            an = math.radians(ang)
            tx, ty = -R1 * math.sin(an), YC + R1 * math.cos(an)
            c.drawCircle(tx, ty, 22, P(GOLD, 0.95 * lobe * a, stroke=7))
            add_glow(c, tx, ty, 60, "#FDE68A", 0.4 * lobe * a)
    c.restore()


def eas_gate(c, x, y, s, a, t, alarm=0.0):
    """The anti-theft gate at a shop door: two white posts with a light on top and invisible waves between them; (x, y) = the middle of the
    floor line between the posts, which stand 380 apart."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    al = clamp(alarm)
    col = mix("#34D399", "#EF4444", al)
    for sg in (-1, 1):
        px = sg * 190
        c.drawRRect(rr(px - 36, -400, 72, 400, 18), lin_paint(px - 36, 0, px + 36, 0, ["#F8FAFC", "#94A3B8"], None, a))
        c.drawRRect(rr(px - 36, -400, 72, 400, 18), P(INK9, 0.85 * a, stroke=4))
        c.drawRRect(rr(px - 20, -382, 40, 70, 12), P("#0B1220", a))
        on = 0.55 + 0.45 * math.sin(t * 14.0) if al > 0.1 else 0.85
        c.drawCircle(px, -347, 12, P(col, a * on))
        add_glow(c, px, -347, 90, col, 0.5 * on * a)
    for i in range(3):
        sine_line(c, -150, -290 + 70 * i, 300, 16, 3, a * (0.35 + 0.35 * al), col=mix(CYAN, "#EF4444", al), lw=5.0, phase=t * 6.0 + i * 1.3)
    if al > 0.05:
        for sg in (-1, 1):
            for i in range(3):
                u = (t * 1.7 + i / 3.0) % 1.0
                c.drawCircle(sg * 190, -347, 30 + 90 * u, P("#EF4444", 0.8 * (1 - u) * al * a, stroke=6))
    c.restore()


def shopper(c, x, y, s, a, t, walk=1.0):
    """A shopper walking to the right with a bag that has a tag on it; (x, y) = the feet, about 300 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    sw = math.sin(t * 8.0) * walk
    for sg in (-1, 1):
        fx = sg * sw * 26
        c.drawLine(sg * 10, -120, fx, -6, P("#1E3A8A", a, stroke=20))
        c.drawRRect(rr(fx - 14, -14, 38, 16, 7), P("#111827", a))
    c.drawRRect(rr(-34, -230, 68, 124, 26), P("#60A5FA", a))
    c.drawRRect(rr(-34, -230, 68, 124, 26), P(INK9, 0.7 * a, stroke=3.5))
    c.drawLine(-20, -208, -30 - sw * 8, -140, P("#E8B48A", a, stroke=14))
    c.drawLine(20, -208, 46, -170, P("#E8B48A", a, stroke=14))
    c.drawCircle(0, -268, 32, P("#E8B48A", a))
    c.drawArc(R(-34, -304, 68, 56), 180, 180, False, P("#2B2530", a))
    c.drawCircle(10, -270, 3.5, P("#0B0B0B", a))
    c.drawRRect(rr(34, -178, 66, 72, 10), P("#F59E0B", a))
    c.drawRRect(rr(34, -178, 66, 72, 10), P(INK9, 0.8 * a, stroke=3.5))
    c.drawArc(R(48, -200, 38, 40), 180, 180, False, P(INK9, a, stroke=5))
    c.drawRRect(rr(46, -168, 28, 18, 4), P("#F8FAFC", a))
    c.drawCircle(60, -159, 4, P("#EF4444", a))
    c.restore()


class EngineValve(Room5, Mix, EpisodeV2):
    BUILD_NO = 186
    LOOK = 3
    FIRST_SET = "front"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "ENGINE VALVE", "ar_sa": "صمام المحرّك"}
    EMPH = {"en": ["ENGINE", "BREATHES", "BREATHE", "PLUGS", "VALVES", "SEAT", "TIGHT", "LIFTS", "MOMENT", "SHAFT", "BUMPS", "BUMP", "CAMS",
                   "SPRING", "PUSH", "CLOSES", "CRANK", "BELT", "CHAIN", "GEARS", "HALF", "STEP", "FOLLOW", "CONGRATS", "YOURSELF", "HELD",
                   "BREATH", "PHOTO", "FULL", "TWICE", "ONCE", "OPEN", "SHUT", "GATE"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["المحرك", "يتنفس", "سدادتين", "صمامات", "مكانها", "تسكر", "يرفع", "اللحظة", "عمود", "بروزات",
                                                    "كامات", "زنبرك", "يدفع", "يسكرها", "الرئيسي", "سير", "سلسلة", "بنص", "التوقيت", "تابعنا",
                                                    "ومبروك", "بنفسك", "حبس", "النفس", "صورة", "كامل", "لفتين", "لفة", "تفتح", "بوابة"]]}
    KEYS = {"ar_sa": {
        ("hook", "ENGINE"): "المحرك", ("hook", "BREATHES"): "يتنفس", ("hook", "PLUGS"): "سدادتين", ("hook", "CUE"): "تسكر",
        ("break1", "OPEN"): "تفتح", ("break1", "SHUT"): "وتسكر", ("break1", "AGAIN"): "وتفتح", ("break1", "BREATHE"): "يتنفس",
        ("fix1", "PLUGS"): "سدادتين", ("fix1", "VALVES"): "صمامات", ("fix1", "SEAT"): "مكانها", ("fix1", "TIGHT"): "تسكر",
        ("break2", "WHO"): "مين", ("break2", "LIFTS"): "يرفع", ("break2", "MOMENT"): "اللحظه",
        ("fix2", "SHAFT"): "عمود", ("fix2", "BUMPS"): "بروزات", ("fix2", "CAMS"): "كامات", ("fix2", "OPEN"): "ويفتحها",
        ("break3", "BUMP"): "البروز", ("break3", "PUSH"): "يدفع", ("break3", "CLOSES"): "يسكرها",
        ("fix3", "SPRING"): "زنبرك", ("fix3", "PUSHES"): "يرجع", ("fix3", "SHUT"): "مكانها", ("fix3", "ROLLS"): "يمر",
        ("break4", "BREATH"): "يتنفس", ("break4", "TWO"): "لفتين", ("break4", "CRANK"): "الرئيسي",
        ("fix4", "BELT"): "فسير", ("fix4", "CHAIN"): "سلسله", ("fix4", "GEARS"): "تلف", ("fix4", "HALF"): "بنص", ("fix4", "STEP"): "التوقيت",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "GATE"): "بوابه",
        ("reveal", "BREATHES"): "يتنفس", ("reveal", "CAM"): "بروز", ("reveal", "SPRING"): "زنبرك", ("reveal", "CRANK"): "يسكرها",
        ("stat", "FULL"): "كامل", ("stat", "TWICE"): "لفتين", ("stat", "ONCE"): "لفه",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "VALVE"): "مثل", ("tag", "HELD"): "حبس", ("tag", "BREATH"): "النفس", ("tag", "PHOTO"): "صوره"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a shop security gate"),
                   "stat": [("2 TURNS", "OF THE CRANK"), ("1 TURN", "OF THE CAM SHAFT")],
                   "L": {"name": "ENGINE VALVE", "hookc": "TWO PLUGS OPEN ON CUE", "openc": "IT MUST OPEN, SHUT, OPEN AGAIN",
                         "breathc": "HOW DOES AN ENGINE BREATHE?", "plugc": "TWO PLUGS IN THE ROOF: VALVES", "sealc": "EACH ONE SEALS IN ITS SEAT",
                         "liftc": "WHO LIFTS A PLUG ON TIME?", "camc": "A CAM ON A SHAFT PRESSES IT OPEN", "bumpc": "THE BUMP OPENS THE PLUG",
                         "pushc": "A BUMP CAN ONLY PUSH", "closec": "WHO CLOSES THE PLUG AGAIN?", "springc": "A SPRING PUSHES IT SHUT",
                         "halfc": "ONE BREATH, TWO CRANK TURNS", "beltc": "A BELT, A CHAIN OR GEARS", "stepc": "HALF SPEED, IN STEP",
                         "rv1": "A CAM OPENS, A SPRING SHUTS", "rv2": "IN STEP WITH THE CRANK", "tag1": "A VALVE IS A HELD BREATH",
                         "tag2": "BEFORE THE FAMILY PHOTO",
                         "u_valve": "VALVE", "u_cam": "CAM", "u_spring": "SPRING", "u_crank": "CRANK", "u_seat": "SEAT", "u_open": "OPEN",
                         "u_shut": "SHUT", "u_stuck": "STUCK OPEN", "u_breath": "1 BREATH", "u_half": "HALF SPEED", "u_belt": "BELT",
                         "u_chain": "CHAIN", "u_gears": "GEARS", "u_in": "AIR IN", "u_out": "SMOKE OUT", "u_shaft": "SHAFT", "u_bump": "BUMP",
                         "u_step": "IN STEP", "u_camshaft": "CAM SHAFT", "u_plug": "PLUG", "u_sealed": "SEALED", "u_cue": "ON CUE",
                         "u_t1": "TURN 1", "u_t2": "TURN 2"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: بوابة الإنذار في المحلات"),
                      "stat": [("لفتين", "للعمود الرئيسي"), ("لفة وحدة", "لعمود الكامات")],
                      "L": {"name": "صمام المحرّك", "hookc": "سدادتين تفتح وتسكر بوقتها", "openc": "لازم تفتح وتسكر وتفتح",
                            "breathc": "كيف يتنفّس المحرّك؟", "plugc": "سدادتين في السقف: صمامات", "sealc": "كل وحدة تنطبق على مكانها",
                            "liftc": "مين يرفع السدادة بوقتها؟", "camc": "عمود فيه كامات يفتح السدادة", "bumpc": "البروز يفتح السدادة",
                            "pushc": "البروز يدفع بس", "closec": "مين يسكرها مرة ثانية؟", "springc": "الزنبرك يرجّعها مكانها",
                            "halfc": "نَفَس وحد = لفتين", "beltc": "سير أو سلسلة أو تروس", "stepc": "نص السرعة، على التوقيت",
                            "rv1": "بروز يفتح وزنبرك يسكر", "rv2": "على توقيت العمود الرئيسي", "tag1": "الصمام مثل حبس النفس",
                            "tag2": "قبل صورة العائلة",
                            "u_valve": "صمام", "u_cam": "كام", "u_spring": "زنبرك", "u_crank": "العمود الرئيسي", "u_seat": "المكان",
                            "u_open": "تفتح", "u_shut": "تسكر", "u_stuck": "عالقة مفتوحة", "u_breath": "نَفَس وحد", "u_half": "نص السرعة",
                            "u_belt": "سير", "u_chain": "سلسلة", "u_gears": "تروس", "u_in": "هواء داخل", "u_out": "دخان طالع",
                            "u_shaft": "العمود", "u_bump": "بروز", "u_step": "على التوقيت", "u_camshaft": "عمود الكامات",
                            "u_plug": "سدادة", "u_sealed": "منطبقة", "u_cue": "بوقتها", "u_t1": "لفة 1", "u_t2": "لفة 2"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        spec = {
            "eng1": ("hook", "ENGINE", 0.15), "breathes1": ("hook", "BREATHES", 0.35), "plugs1": ("hook", "PLUGS", 0.65), "cue1": ("hook", "CUE", 0.92),
            "open2": ("break1", "OPEN", 0.15), "shut2": ("break1", "SHUT", 0.28), "again2": ("break1", "AGAIN", 0.45),
            "breathe2": ("break1", "BREATHE", 0.9),
            "plugs3": ("fix1", "PLUGS", 0.2), "valves3": ("fix1", "VALVES", 0.4), "seat3": ("fix1", "SEAT", 0.62), "tight3": ("fix1", "TIGHT", 0.92),
            "who4": ("break2", "WHO", 0.2), "lifts4": ("break2", "LIFTS", 0.5), "moment4": ("break2", "MOMENT", 0.9),
            "shaft5": ("fix2", "SHAFT", 0.2), "bumps5": ("fix2", "BUMPS", 0.4), "cams5": ("fix2", "CAMS", 0.55), "opens5": ("fix2", "OPEN", 0.92),
            "bump6": ("break3", "BUMP", 0.2), "push6": ("break3", "PUSH", 0.45), "closes6": ("break3", "CLOSES", 0.85),
            "spring7": ("fix3", "SPRING", 0.25), "pushes7": ("fix3", "PUSHES", 0.45), "shut7": ("fix3", "SHUT", 0.7), "rolls7": ("fix3", "ROLLS", 0.9),
            "breath8": ("break4", "BREATH", 0.3), "two8": ("break4", "TWO", 0.55), "crank8": ("break4", "CRANK", 0.92),
            "belt9": ("fix4", "BELT", 0.15), "chain9": ("fix4", "CHAIN", 0.3), "gears9": ("fix4", "GEARS", 0.42), "half9": ("fix4", "HALF", 0.7),
            "step9": ("fix4", "STEP", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "next10": ("cta", "GATE", 0.9),
            "breathes11": ("reveal", "BREATHES", 0.15), "cam11": ("reveal", "CAM", 0.4), "spring11": ("reveal", "SPRING", 0.6),
            "crank11": ("reveal", "CRANK", 0.9),
            "full12": ("stat", "FULL", 0.2), "twice12": ("stat", "TWICE", 0.4), "once12": ("stat", "ONCE", 0.75),
            "cong13": ("closer", "CONGRATS", 0.16),
            "valve14": ("tag", "VALVE", 0.12), "held14": ("tag", "HELD", 0.4), "breath14": ("tag", "BREATH", 0.55), "photo14": ("tag", "PHOTO", 0.9)}
        self.anchors(spec)
        T["cong2"] = T["cong13"]
        chain(T, ["eng1", "breathes1", "plugs1", "cue1"], 0.5)
        chain(T, ["open2", "shut2", "again2", "breathe2"], 0.7)
        chain(T, ["plugs3", "valves3", "seat3", "tight3"], 0.6)
        chain(T, ["who4", "lifts4", "moment4"], 0.6)
        chain(T, ["shaft5", "bumps5", "cams5", "opens5"], 0.6)
        chain(T, ["bump6", "push6", "closes6"], 0.6)
        chain(T, ["spring7", "pushes7", "shut7", "rolls7"], 0.6)
        chain(T, ["breath8", "two8", "crank8"], 0.7)
        chain(T, ["belt9", "chain9", "gears9", "half9", "step9"], 0.5)
        chain(T, ["breathes11", "cam11", "spring11", "crank11"], 0.7)
        chain(T, ["valve14", "held14", "breath14", "photo14"], 0.6)
        T["f1end"] = min(T["tight3"] + 1.5, s("break2") - 0.5)
        T["f2end"] = min(T["opens5"] + 1.6, s("break3") - 0.5)
        T["f3end"] = min(T["rolls7"] + 1.6, s("break4") - 0.5)
        T["f4end"] = min(T["step9"] + 1.6, s("cta") - 0.5)
        T["s1"] = max(T["twice12"], s("stat") + 0.9)
        T["s2"] = max(T["once12"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "chamber", 1), ("break2", "cam", -1), ("break3", "spring", 1), ("break4", "half", -1),
                           ("cta", "teaser", 1), ("reveal", "front", -1), ("stat", "stat", 1), ("closer", "front", -1), ("tag", "tag", 1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["breathe2"], T["f1end"]), (T["moment4"], T["f2end"]), (T["closes6"], T["f3end"]), (T["crank8"], T["f4end"])]
        self.shakes = [(T["breathe2"] - 0.1, 0.25, 3), (T["f1end"], 0.3, 4), (T["moment4"], 0.3, 4), (T["f2end"], 0.3, 4),
                       (T["closes6"], 0.35, 5), (T["f3end"], 0.3, 4), (T["crank8"], 0.3, 4), (T["f4end"], 0.3, 4),
                       (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ small pieces
    def _kk(self, t, key, d=0.4):
        return e_back(prog(t, self.T[key] - 0.1, self.T[key] + d))

    def _lab(self, c, key, x, y, size, col, k, a, tx=None, ty=None, ax=None, ay=None):
        """A label that pops in with k, and an arrow from it to (tx, ty) when given."""
        if k <= 0.02:
            return
        self.say(c, key, x, y, size, col, a=clamp(k * 1.5) * a)
        if tx is not None:
            arrow(c, ax if ax is not None else x, ay if ay is not None else y + 14, tx, ty, col, 0.9 * a * clamp(k), w=6, head=16)

    def _pill(self, c, key, x, y, col, k, a):
        if k <= 0.02:
            return
        c.save()
        c.translate(x, y)
        c.scale(k, k)
        c.drawRRect(rr(-130, -40, 260, 80, 40), P(col, a))
        c.drawRRect(rr(-130, -40, 260, 80, 40), P("#0B1220", 0.85 * a, stroke=4))
        self.say(c, key, 0, 14, 40, "#0B1220", a=a)
        c.restore()

    # ------------------------------------------------------------------ set: front (hook, reveal, closer)
    def draw_front(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "reveal", "closer"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4))
        a = clamp(k * 1.5)
        if ph == "hook":
            self._front_hook(c, t, k, a)
        elif ph == "reveal":
            self._front_reveal(c, t, k, a)
        else:
            self._front_closer(c, t, k, a)
        self._end(c)

    def _front_hook(self, c, t, k, a):
        T = self.T
        kk = lambda key, d=0.45: self._kk(t, key, d)
        ke = clamp(kk("eng1", 0.5))
        ph = (t - T["eng1"]) / 1.15 + 0.5
        st = engine_state(ph)
        sc_ = 1.08
        cyl_cut(c, 540, 800, sc_ * ke, a * clamp(ke * 1.5), t=t, **st)
        kb = clamp(kk("breathes1"))
        if kb > 0.02:
            self._lab(c, "u_in", 200, 590, 38, CYAN, kb, a, tx=368, ty=640, ax=290, ay=610)
            self._lab(c, "u_out", 880, 590, 38, "#CBD5E1", kb, a, tx=800, ty=624, ax=724, ay=642)
        kp = clamp(kk("plugs1"))
        if kp > 0.02:
            for sg, key in ((-1, "v_in"), (1, "v_ex")):
                px = 540 + sg * 66 * sc_
                c.drawCircle(px, 806, 56 * kp, P(GOLD, 0.9 * a * kp, stroke=6))
                add_glow(c, px, 806, 100, "#FDE68A", 0.6 * st[key] * a)
            self._lab(c, "u_plug", 190, 800, 38, GOLD, kp, a, tx=420, ty=806, ax=262, ay=806)
            self._lab(c, "u_plug", 890, 800, 38, GOLD, kp, a, tx=660, ty=806, ax=818, ay=806)
        kc = clamp(kk("cue1"))
        if kc > 0.02:
            opn = max(st["v_in"], st["v_ex"])
            analog(c, 905, 1020, 62 * kc, a * clamp(kc * 1.5), m=90.0 * ph, h=40.0, glow=clamp(opn))
            self.say(c, "u_cue", 905, 1128, 34, GOLD, a=clamp(kc * 1.5) * a)

    def _front_reveal(self, c, t, k, a):
        T = self.T
        kk = lambda key, d=0.45: self._kk(t, key, d)
        t0v = min(T["breathes11"], self.tl.s("reveal") + 0.2)          # the valve comes with the beat, not 0.6 s later with the word
        kv = clamp(e_back(prog(t, t0v - 0.1, t0v + 0.5)))
        kc_, ks, kr = clamp(kk("cam11")), clamp(kk("spring11")), clamp(kk("crank11"))
        x0, vy, sc_ = 400.0, 985.0, 0.95
        ang = 150.0 * (t - T["cam11"]) - 20.0
        d = d_cam(ang) * kc_
        valve_asm(c, x0, vy, sc_ * kv, a * clamp(kv * 1.5), ang=ang, d=d, spring=ks, cam=kc_, glow=clamp(d / 40.0) * 0.8)
        if kv > 0.5:
            self._lab(c, "u_valve", 170, 1010, 36, GOLD, kv, a, tx=352, ty=985, ax=250, ay=1000)
        if kc_ > 0.02:
            self._lab(c, "u_cam", 170, 690, 36, PINK, kc_, a, tx=322, ty=715, ax=235, ay=700)
        if ks > 0.02:
            self._lab(c, "u_spring", 170, 850, 36, "#E2E8F0", ks, a, tx=360, ty=866, ax=262, ay=860)
        if kr > 0.02:
            cx_, cy_ = 850.0, 1000.0
            pulley(c, cx_, cy_, 64 * kr, ang=2.0 * ang, a=a * clamp(kr * 1.5), mark=True)
            dashed_line(c, cx_ - 10, cy_ - 74, x0 + 76, 722, GOLD, 0.9 * a * clamp(kr), w=6, ph=-t * 40)
            self._lab(c, "u_crank", cx_, cy_ + 112, 36, CYAN, kr, a)
            self._lab(c, "u_step", 640, 900, 34, GOLD, kr, a)

    def _front_closer(self, c, t, k, a):
        s = self.tl.s
        ang = 150.0 * (t - s("closer")) + 20.0
        d = d_cam(ang)
        valve_asm(c, 540.0, 985.0, 1.05 * clamp(k), a, ang=ang, d=d, spring=1.0, cam=1.0, glow=clamp(d / 40.0) * 0.8)
        for dx, dy, ss_, ph_ in ((-400, -240, 1.0, 0.0), (390, -260, 0.8, 1.7), (-390, 120, 0.7, 3.1), (400, 140, 0.9, 2.2)):
            star4(c, 540 + dx, 850 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)

    def ui_front(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, GOLD, 46)], s("break1") - 0.1)
        elif ph == "reveal":
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["crank11"] - 0.3, GOLD, 44)], s("stat") - 0.1)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: chamber (break1: a door opens, shuts, opens; fix1: two plugs in the roof)
    def draw_chamber(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break1", "fix1"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break1"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        if first:
            self._chamber_break(c, t, k, a)
        else:
            self._chamber_fix(c, t, k, a)
        self._end(c)

    def _chamber_break(self, c, t, k, a):
        T = self.T
        kk = lambda key, d=0.4: self._kk(t, key, d)
        ex, ey = 400.0, 800.0
        cyl_cut(c, ex, ey, 1.0 * clamp(k), a, piston=0.3, ports=False, t=t)
        o1 = e_out(prog(t, T["open2"] - 0.05, T["open2"] + 0.3))
        sh = e_out(prog(t, T["shut2"] - 0.05, T["shut2"] + 0.3))
        o2 = e_out(prog(t, T["again2"] - 0.05, T["again2"] + 0.3))
        op = clamp(o1 - sh + o2)
        if op > 0.02:
            c.drawRect(R(ex - 60, ey - 9, 120, 9), P("#0B1220", 0.95 * a * clamp(op * 3)))
            for i in range(5):
                u = (t * 1.1 + i / 5.0) % 1.0
                c.drawCircle(ex - 44 + 22 * i, ey + 16 + 70 * u, 8, P("#7DD3FC", 0.85 * a * op * (1.0 - 0.5 * u)))
        c.save()
        c.translate(ex - 60, ey)
        c.rotate(80.0 * op)
        c.drawRRect(rr(0, -8, 120, 16, 6), lin_paint(0, -8, 0, 8, ["#FDE68A", "#F59E0B"], None, a))
        c.drawRRect(rr(0, -8, 120, 16, 6), P(INK9, 0.85 * a, stroke=3.5))
        c.restore()
        self._pill(c, "u_open", 830, 700, GL, clamp(kk("open2")), a)
        self._pill(c, "u_shut", 830, 810, "#F87171", clamp(kk("shut2")), a)
        self._pill(c, "u_open", 830, 920, GL, clamp(kk("again2")), a)
        kq = clamp(kk("breathe2", 0.4))
        if kq > 0.02:
            self.q(c, t, T["breathe2"], 830, 1130, 150)

    def _chamber_fix(self, c, t, k, a):
        T = self.T
        kk = lambda key, d=0.4: self._kk(t, key, d)
        ex, ey, es = 380.0, 800.0, 0.95
        kp = clamp(kk("plugs3", 0.5))
        cyl_cut(c, ex, ey, es, a, piston=0.35, ports=False, t=t)
        if kp > 0.02:
            cyl_cut(c, ex, ey, es, a * kp, piston=0.35, ports=True, plugs=True, t=t)
            for sg in (-1, 1):
                c.drawCircle(ex + sg * 66 * es, ey + 6, 52 * es * kp, P(GOLD, 0.9 * a * kp, stroke=6))
        kv = clamp(kk("valves3"))
        if kv > 0.02:
            self._lab(c, "u_valve", 135, 700, 38, GOLD, kv, a, tx=ex - 66 * es - 22, ty=ey - 190, ax=205, ay=690)
            self._lab(c, "u_valve", 625, 660, 38, GOLD, kv, a, tx=ex + 66 * es + 22, ty=ey - 190, ax=580, ay=674)
        ks = clamp(kk("seat3", 0.5))
        if ks > 0.02:
            ix, iy = 850.0, 1010.0
            c.drawRRect(rr(705, 600, 290, 580, 26), P("#0F172A", 0.55 * a * ks))
            c.drawRRect(rr(705, 600, 290, 580, 26), P(CYAN, 0.8 * a * ks, stroke=4))
            d_in = 30.0 * (0.5 + 0.5 * math.sin((t - T["seat3"]) * 4.0)) * (1.0 - e_out(prog(t, T["tight3"] - 0.25, T["tight3"] + 0.15)))
            valve_asm(c, ix, iy, 0.8 * ks, a * clamp(ks * 1.5), d=d_in)
            self._lab(c, "u_seat", 925, 880, 34, CYAN, ks, a, tx=907, ty=996, ax=925, ay=902)
            kt = clamp(kk("tight3", 0.5))
            if kt > 0.02:
                check_mark(c, ix, 700, kt, a, size=34, lw=14)
                self.say(c, "u_sealed", ix, 770, 34, GL, a=clamp(kt * 1.5) * a)

    def ui_chamber(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break1":
            self.seq([("openc", s("break1") + 0.1, CYAN, 42), ("breathc", T["breathe2"] - 0.3, WARN, 44)], s("fix1") - 0.1)
            self.badge("alert", T["breathe2"] + 0.1, s("fix1") - 0.2, x=950, y=520)
            self.red(T["breathe2"] + 0.1, 1.0)
        else:
            self.seq([("plugc", s("fix1") + 0.1, CYAN, 42), ("sealc", T["seat3"] - 0.3, GOOD, 44)], s("break2") - 0.1)
            self.badge("check", T["f1end"], s("break2") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: cam (break2: who lifts the plug on time?; fix2: a cam presses it open)
    def draw_cam(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break2", "fix2"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break2"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            jig = 26.0 * math.sin(math.pi * clamp(prog(t, T["lifts4"], T["lifts4"] + 0.9)))
            valve_asm(c, AX, AVY, 1.0 * clamp(k), a, d=jig)
            if clamp(kk("who4")) > 0.02:
                self.q(c, t, T["who4"], AX, 740, 200)
            kc2 = clamp(kk("moment4", 0.45))
            if kc2 > 0.02:
                analog(c, 870, 730, 84 * kc2, a * clamp(kc2 * 1.5), m=360.0 * prog(t, T["moment4"], T["moment4"] + 1.6), h=60.0,
                       glow=0.5 + 0.5 * math.sin(t * 8.0))
        else:
            kc_ = clamp(kk("shaft5", 0.5))
            ang = 150.0 * (t - T["opens5"])
            d = d_cam(ang) * kc_
            kb = clamp(kk("bumps5"))
            pul = 0.5 + 0.5 * math.sin(t * 7.0)
            valve_asm(c, AX, AVY, 1.0, a, ang=ang, d=d, cam=kc_, glow=clamp(d / 40.0) * 0.8, hub=clamp(kk("shaft5", 0.5)) * (1.0 - clamp(kk("bumps5"))),
                      lobe=kb * (0.6 + 0.4 * pul))
            cy_ = AVY + YC
            if kc_ > 0.5:
                arc_arrow(c, AX, cy_, 118, 205, 335, GOLD, 0.9 * a * kc_, w=7, head=20)
            ksh = clamp(kk("shaft5"))
            if ksh > 0.02:
                self._lab(c, "u_shaft", 230, 600, 38, GOLD, ksh, a, tx=AX - 16, ty=cy_ - 4, ax=310, ay=612)
            if kb > 0.02:
                tx = AX - R1 * math.sin(math.radians(ang))
                ty = cy_ + R1 * math.cos(math.radians(ang))
                self._lab(c, "u_bump", 860, 590, 38, GOLD, kb, a, tx=tx + 28 * (1 if tx > AX else 0.4), ty=ty - 4, ax=800, ay=606)
            kcm = clamp(kk("cams5"))
            if kcm > 0.02:
                self._lab(c, "u_cam", 215, 770, 40, PINK, kcm, a, tx=AX - 76, ty=cy_ + 20, ax=290, ay=766)
            ko = clamp(kk("opens5", 0.5))
            if ko > 0.02:
                self._lab(c, "u_open", 880, 985, 40, GL, ko, a, tx=AX + 70, ty=AVY + 6, ax=800, ay=985)
        self._end(c)

    def ui_cam(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break2":
            self.seq([("liftc", s("break2") + 0.1, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["moment4"] + 0.1, s("fix2") - 0.2, x=950, y=520)
            self.red(T["moment4"] + 0.1, 1.0)
        else:
            self.seq([("camc", s("fix2") + 0.1, CYAN, 42), ("bumpc", T["opens5"] - 0.4, GOOD, 44)], s("break3") - 0.1)
            self.badge("check", T["f2end"], s("break3") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: spring (break3: a bump can only push; fix3: a spring pushes it shut)
    def draw_spring(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break3", "fix3"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break3"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        cy_ = AVY + YC
        if first:
            tp = T["push6"] + 0.05                                  # the bump presses the plug all the way down, then rolls away
            if t <= tp:
                ang = -100.0 + 100.0 * e_io(prog(t, tp - 1.3, tp))
            else:
                ang = 150.0 * e_io(prog(t, tp, tp + 1.4))
            d = d_cam(ang) if ang <= 0 else d_cam(0.0)
            valve_asm(c, AX, AVY, 1.0, a, ang=ang, d=d, cam=1.0, glow=clamp(d / 40.0) * 0.8)
            kb = clamp(kk("bump6"))
            if kb > 0.02:
                self._lab(c, "u_bump", 215, 640, 38, PINK, kb, a, tx=AX - 90, ty=cy_ + 20, ax=290, ay=650)
            kq = clamp(kk("closes6", 0.45))
            if kq > 0.02:
                self.q(c, t, T["closes6"], 870, 800, 190)
                self._lab(c, "u_stuck", 880, 1120, 40, RL, kq, a, tx=AX + 76, ty=AVY + 46, ax=770, ay=1104)
        else:
            ta, tb = T["pushes7"], T["rolls7"]
            ang = lerp(130.0, 470.0, e_io(prog(t, ta + 0.2, tb + 1.2)))
            ret = e_out(prog(t, ta, ta + 0.5))
            d = lerp(40.0, d_cam(ang), ret)
            ksp = clamp(kk("spring7", 0.5))
            valve_asm(c, AX, AVY, 1.0, a, ang=ang, d=d, spring=ksp, cam=1.0, glow=0.0)
            if ksp > 0.02:
                self._lab(c, "u_spring", 215, 850, 40, "#E2E8F0", ksp, a, tx=AX - 82, ty=AVY - 112, ax=300, ay=852)
            kp = clamp(kk("pushes7"))
            if kp > 0.02 and ret < 0.98:
                for sg in (-1, 1):
                    arrow(c, AX + sg * 96, AVY - 40, AX + sg * 96, AVY - 150, GL, 0.9 * a * kp, w=8, head=20)
            ks2 = clamp(kk("shut7"))
            if ks2 > 0.02:
                self._lab(c, "u_shut", 860, 985, 40, GL, ks2, a, tx=AX + 70, ty=AVY + 6, ax=790, ay=985)
        self._end(c)

    def ui_spring(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break3":
            self.seq([("pushc", s("break3") + 0.1, CYAN, 44), ("closec", T["closes6"] - 0.3, WARN, 44)], s("fix3") - 0.1)
            self.badge("alert", T["closes6"] + 0.1, s("fix3") - 0.2, x=950, y=520)
            self.red(T["closes6"] + 0.1, 1.0)
        else:
            self.seq([("springc", s("fix3") + 0.1, GOOD, 44)], s("break4") - 0.1)
            self.badge("check", T["f3end"], s("break4") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: half (break4: one breath is two crank turns; fix4: a belt turns the cam at half speed)
    def draw_half(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("break4", "fix4"))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        first = ph == "break4"
        k = e_back(prog(t, s(ph) - 0.1, s(ph) + 0.4)) if first else 1.0
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        if first:
            ta = T["breath8"] - 0.3
            per = clamp((T["crank8"] + 0.2 - ta) / 2.0, 1.1, 1.9)
            angc = 360.0 * max(0.0, t - ta) / per
            pcx, pcy, pr = 540.0, 930.0, 118.0
            pulley(c, pcx, pcy, pr * clamp(k), angc, a)
            for i, key in enumerate(("u_t1", "u_t2")):
                dx = pcx + (-70 if i == 0 else 70)
                on = angc >= 360.0 * (i + 1)
                c.drawCircle(dx, 1118, 24, P(GOLD if on else "#334155", a))
                c.drawCircle(dx, 1118, 24, P("#0B1220", 0.8 * a, stroke=4))
            kb = clamp(kk("breath8", 0.45))
            if kb > 0.02:
                done = angc >= 720.0
                c.save()
                c.translate(240, 700)
                c.scale(kb, kb)
                c.drawRRect(rr(-150, -50, 300, 100, 34), P(GL if done else "#F8FAFC", a))
                c.drawRRect(rr(-150, -50, 300, 100, 34), P("#0B1220", 0.85 * a, stroke=5))
                self.say(c, "u_breath", 0, 14, 44, "#0B1220", a=a)
                c.restore()
            kc_ = clamp(kk("crank8", 0.45))
            if kc_ > 0.02:
                self._lab(c, "u_crank", 850, 760, 38, CYAN, kc_, a, tx=pcx + 96, ty=pcy - 70, ax=800, ay=772)
        else:
            ta = T["belt9"] - 0.3
            angc = 300.0 * max(0.0, t - ta)
            x1, y1, r1 = 290.0, 1070.0, 62.0
            x2, y2, r2 = 700.0, 965.0, 124.0
            kb = clamp(kk("belt9", 0.5))
            tiles = (("belt9", 200.0, "u_belt"), ("chain9", 540.0, "u_chain"), ("gears9", 880.0, "u_gears"))
            for key, tx_, lk in tiles:
                kt = clamp(kk(key, 0.45))
                lit = 1.0 if kt > 0.02 else 0.0
                c.drawRRect(rr(tx_ - 135, 588, 270, 128, 22), P("#0F172A", 0.7 * a))
                c.drawRRect(rr(tx_ - 135, 588, 270, 128, 22), P(GOLD if lit else "#475569", (0.95 if lit else 0.6) * a, stroke=5))
                al = a * (1.0 if lit else 0.5)
                if lk == "u_belt":
                    belt(c, tx_ - 56, 640, 24, tx_ + 56, 640, 24, al, t=t, speed=0.2 * lit)
                    pulley(c, tx_ - 56, 640, 24, angc, al, mark=False)
                    pulley(c, tx_ + 56, 640, 24, angc * 0.5, al, mark=False)
                elif lk == "u_chain":
                    belt(c, tx_ - 56, 640, 24, tx_ + 56, 640, 24, al, t=t, col="#CBD5E1", speed=0.35 * lit)
                    pulley(c, tx_ - 56, 640, 24, angc, al, mark=False, teeth=8)
                    pulley(c, tx_ + 56, 640, 24, angc * 0.5, al, mark=False, teeth=8)
                else:
                    pulley(c, tx_ - 30, 640, 30, angc, al, mark=False, teeth=8)
                    pulley(c, tx_ + 32, 640, 30, -angc + 22.5, al, mark=False, teeth=8)
                self.say(c, lk, tx_, 696, 28, "#E2E8F0", a=al)
            if kb > 0.02:
                belt(c, x1, y1, r1 * kb, x2, y2, r2 * kb, a * clamp(kb * 1.5), t=t, speed=0.12)
                pulley(c, x1, y1, r1 * kb, angc, a)
                pulley(c, x2, y2, r2 * kb, angc * 0.5, a)
                if kb > 0.5:
                    self._lab(c, "u_crank", x1, y1 + 100, 34, CYAN, kb, a)
                    self._lab(c, "u_camshaft", x2, y2 + r2 + 52, 34, PINK, kb, a)
            kh = clamp(kk("half9", 0.5))
            if kh > 0.02:
                arc_arrow(c, x2, y2, r2 + 30, 200, 330, GOLD, 0.9 * a * kh, w=7, head=20)
                self._lab(c, "u_half", x2, y2 - r2 - 48, 36, GOLD, kh, a)
            kst = clamp(kk("step9", 0.5))
            if kst > 0.02:
                self._lab(c, "u_step", 290, 820, 36, GL, kst, a)
                check_mark(c, 290, 895, kst, a, size=30, lw=12)
        self._end(c)

    def ui_half(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "break4":
            self.seq([("halfc", s("break4") + 0.1, CYAN, 44)], s("fix4") - 0.1)
            self.badge("alert", T["crank8"] + 0.1, s("fix4") - 0.2, x=950, y=520)
            self.red(T["crank8"] + 0.1, 1.0)
        else:
            self.seq([("beltc", s("fix4") + 0.1, CYAN, 44), ("stepc", T["half9"] - 0.3, GOOD, 44)], s("cta") - 0.1)
            self.badge("check", T["f4end"], s("cta") - 0.15, x=950, y=520)

    # ------------------------------------------------------------------ set: teaser (cta: a shop security gate is next)
    def draw_teaser(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "cta", light=(540, 860), stars=0.9)
        k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
        a = clamp(k * 1.5)
        g = prog(t, T["next10"] - 0.1, T["next10"] + 0.35)
        alarm = clamp(prog(t, T["next10"] - 0.05, T["next10"] + 0.2))
        eas_gate(c, 540, 1150, 1.05 * clamp(k), a, t, alarm=alarm)
        wx = lerp(180.0, 540.0, e_io(prog(t, s("cta") + 0.2, T["next10"] + 0.1))) + 40.0 * e_out(prog(t, T["next10"] + 0.1, T["next10"] + 1.0))
        shopper(c, wx, 1150, 1.15 * clamp(k), a, t, walk=1.0 - 0.9 * e_out(prog(t, T["next10"] + 0.2, T["next10"] + 0.8)))
        for dx, dy, ss_, ph_ in ((-380, -250, 0.8, 0.0), (370, -330, 0.7, 1.7), (-320, -90, 0.6, 3.1)):
            star4(c, 540 + dx, 900 + dy, ss_ * clamp(g) * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    # ------------------------------------------------------------------ set: stat (the crank turns twice, the cam shaft once)
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self._plain(c, t, "stat", light=(540, 860))
        k = e_back(prog(t, s("stat") - 0.1, s("stat") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.45: e_back(prog(t, T[key] - 0.1, T[key] + d))
        xc, xm = self.STAT_XS[1 if self.rtl else 0]
        yc_, ym = 930.0, 880.0
        rc, rm = 92.0, 184.0
        u = prog(t, T["s1"], T["s2"] + 1.4)
        angm = 360.0 * u
        angc = 720.0 * u
        belt(c, xc, yc_, rc, xm, ym, rm, a * clamp(k * 1.5), t=t, speed=0.1 * (1.0 if 0.0 < u < 1.0 else 0.0))
        pulley(c, xc, yc_, rc * clamp(k), angc, a)
        pulley(c, xm, ym, rm * clamp(k), angm, a)
        k1, k2 = clamp(kk("s1")), clamp(kk("s2"))
        if k1 > 0.02:
            c.drawCircle(xc, yc_, rc + 16, P(GOLD, 0.9 * a * k1, stroke=7))
            for i in range(2):
                dx = xc + (-34 if i == 0 else 34)
                c.drawCircle(dx, 1100, 19, P(GOLD if angc >= 360.0 * (i + 1) - 0.01 else "#334155", a * k1))
                c.drawCircle(dx, 1100, 19, P("#0B1220", 0.8 * a * k1, stroke=3.5))
        if k2 > 0.02:
            c.drawCircle(xm, ym, rm + 16, P(CYAN, 0.9 * a * k2, stroke=7))
            c.drawCircle(xm, 1150, 19, P(CYAN if angm >= 359.9 else "#334155", a * k2))
            c.drawCircle(xm, 1150, 19, P("#0B1220", 0.8 * a * k2, stroke=3.5))
        self._end(c)

    # ------------------------------------------------------------------ set: tag (a family holds its breath before the photo)
    def draw_tag(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("tag",))
        self._room(c, t, floor=False, wall=WALL)
        self._clip(c)
        k = e_back(prog(t, s("tag") - 0.1, s("tag") + 0.4))
        a = clamp(k * 1.5)
        kk = lambda key, d=0.4: self._kk(t, key, d)
        c.save()
        c.translate(540, 880)
        c.scale(clamp(k), clamp(k), )
        c.translate(-540, -880)
        c.drawRRect(rr(110, 640, 860, 500, 30), P("#E2E8F0", a))
        c.save()
        c.clipRRect(rr(140, 670, 800, 440, 16), doAntiAlias=True)
        c.drawRect(R(140, 670, 800, 440), lin_paint(0, 670, 0, 1110, ["#33508F", "#1F2D55"], None, a))
        tf = T["photo14"]
        hold = clamp(kk("held14", 0.6))
        rel = e_out(prog(t, tf + 0.2, tf + 0.7))
        puff = clamp(hold * (1.0 - rel))
        for fx, fy, fr, col, shirt, hair in ((300, 905, 108, "#E8B48A", "#3B82F6", "#2B2530"), (540, 980, 84, "#F1C27D", "#34D399", "#7C4A1E"),
                                              (780, 905, 108, "#C68642", "#F472B6", "#1F1A1C")):
            c.drawRRect(rr(fx - fr * 1.25, fy + fr * 0.95, fr * 2.5, 220, 60), P(shirt, a))
            c.drawRRect(rr(fx - fr * 1.25, fy + fr * 0.95, fr * 2.5, 220, 60), P("#0B1220", 0.7 * a, stroke=4))
            face_puff(c, fx, fy, fr, puff, a, t=t, col=col, hair=hair, look=0.0)
        c.restore()
        c.drawRRect(rr(110, 640, 860, 500, 30), P(GOLD, a, stroke=14))
        c.restore()
        if t >= tf:
            f = max(0.0, 1.0 - (t - tf) / 0.4)
            if f > 0.01:
                c.drawRect(R(50, 560, 980, 640), P("#FFFFFF", 0.9 * f))
            ksp = e_out(prog(t, tf, tf + 0.5))
            if 0.01 < ksp < 0.99:
                for dx, dy, ss_, ph_ in ((-420, -330, 1.0, 0.0), (420, -320, 0.9, 1.7), (-430, 250, 0.7, 3.1), (430, 260, 0.8, 2.2)):
                    star4(c, 540 + dx, 900 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9 * (1.0 - ksp))
        self._end(c)

    def ui_tag(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 44), ("tag2", T["breath14"] - 0.2, CYAN, 44)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 1905), -10), (0.1, sfx.pop(1906), -6), (T["eng1"], sfx.pop(1907), -6), (T["breathes1"], sfx.pop(1908), -6),
              (T["plugs1"], sfx.pop(1909), -6), (T["cue1"], sfx.click(1910), -4)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 1911), -6), (T["open2"], sfx.click(1912), -6), (T["shut2"], sfx.click(1913), -6),
               (T["again2"], sfx.click(1914), -6), (T["breathe2"], sfx.pop(1915), -6), (T["breathe2"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 1916), -6), (T["plugs3"], sfx.pop(1917), -6), (T["valves3"], sfx.pop(1918), -6),
               (T["seat3"], sfx.pop(1919), -6), (T["tight3"], sfx.thud(0.3), -6), (T["f1end"], sfx.ding(), -8), (T["f1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 1920), -6), (T["who4"], sfx.pop(1921), -6), (T["lifts4"], sfx.click(1922), -6),
               (T["moment4"], sfx.womp(), -10), (T["moment4"] + 0.15, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 1923), -6), (T["shaft5"], sfx.pop(1924), -6), (T["bumps5"], sfx.pop(1925), -6),
               (T["cams5"], sfx.pop(1926), -6), (T["opens5"], sfx.click(1927), -4), (T["f2end"], sfx.ding(), -8), (T["f2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 1928), -6), (T["bump6"], sfx.pop(1929), -6), (T["push6"], sfx.thud(0.3), -6),
               (T["closes6"], sfx.buzz(0.4), -14), (T["closes6"] + 0.1, sfx.womp(), -10), (T["closes6"] + 0.25, sfx.alarm(2, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 1930), -6), (T["spring7"], sfx.pop(1931), -6), (T["pushes7"], sfx.thud(0.25), -8),
               (T["shut7"], sfx.click(1932), -4), (T["rolls7"], sfx.pop(1933), -6), (T["f3end"], sfx.ding(), -8), (T["f3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 1934), -6), (T["breath8"], sfx.pop(1935), -6), (T["two8"], sfx.click(1936), -6),
               (T["crank8"], sfx.pop(1937), -6), (T["crank8"] + 0.1, sfx.womp(), -10)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 1938), -6), (T["belt9"], sfx.pop(1939), -6), (T["chain9"], sfx.pop(1940), -6),
               (T["gears9"], sfx.pop(1941), -6), (T["half9"], sfx.pop(1942), -6), (T["step9"], sfx.click(1943), -4),
               (T["f4end"], sfx.ding(), -8), (T["f4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(1944), 0), (T["follow"] - 0.15, sfx.pop(1945), -4), (T["next10"], sfx.alarm(3, 1500.0), -14),
               (T["next10"] + 0.1, sfx.sparkle(0.8, 8, 1946), -8)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 1947), -6), (min(T["breathes11"], s("reveal") + 0.2) + 0.05, sfx.pop(1948), -6), (T["cam11"], sfx.pop(1949), -6),
               (T["spring11"], sfx.pop(1950), -6), (T["crank11"], sfx.pop(1951), -6), (T["crank11"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 1952), -6), (T["s1"], sfx.pop(1953), -3), (T["s2"], sfx.pop(1954), -3),
               (T["s1"] + 0.3, sfx.riser(1.8, 1955), -14), (T["s2"] + 0.2, sfx.beep(1800.0, 0.1), -8)]
        ev += [(T["cong2"], sfx.pop(1956), -2), (T["cong2"], sfx.sparkle(1.4, 18, 1957), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 1958), -6), (T["valve14"], sfx.pop(1959), -6), (T["held14"], sfx.pop(1960), -6),
               (T["photo14"], sfx.click(1961), -2), (T["photo14"] + 0.05, sfx.sparkle(0.9, 8, 1962), -6)]
        return ev


NAME = "enginevalve"
EPISODE = EngineValve
