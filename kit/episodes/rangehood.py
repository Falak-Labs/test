"""Episode 169 - the range hood (STYLE v4, look 3).  A hood over a stove pulls the cooking air up with a fan; a metal mesh filter
catches the grease (you wash it); a duct carries the smoke out of the house; where no duct fits, a ductless hood pushes the air
through a charcoal filter and sends it back (charcoal cannot be washed, replace it about every six months at most; the heat and
steam stay in the kitchen) - the researched entry in kit/series/LINEUP.md.  Made-up kitchen, no brands.

Sets: kitchen (hook: the air comes back; break1: smoke and steam fill the room; cta: a UPS teaser; closer: the finished hood),
hood (fix1: a hood and a fan; break2: grease on the fan and the pipe), mesh (fix2: the mesh catches grease, a tap washes it;
break3: the air that gets through is still dirty), duct (fix3: a duct through the ceiling and out of the roof; break4: a block
of flats, no way up), charcoal (fix4: ductless hood and a charcoal pad; reveal: duct against ductless), stat, bath (tag: the
smoke takes a bubble bath and comes back).
"""
from v2_base import *  # noqa: F401,F403
from b3mix import Mix
from b4util import *  # noqa: F401,F403
from shampoo import star4  # noqa: F401
from plasmaball import xmark  # noqa: F401
from rustspray import chain, check_mark  # noqa: F401

CYAN, GOLD, PINK = "#7DD3FC", "#FBBF24", "#F472B6"
SMK, GRS, WTR = "#9CA3AF", "#D97706", "#38BDF8"
PANEL = (50, 560, 980, 640)
CY = 1090            # the top of the counter


# ---------------------------------------------------------------------------------------------- icons
def hood_shell(c, x, y, s=1.0, a=1.0, lit=1.0, chimney=140, coat=0.0, grille=0.0):
    """A range hood, front view. (x, y) = the middle of the lower edge; the canopy is 600 wide and 120 tall at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if chimney > 0:
        c.drawRRect(rr(-70, -110 - chimney, 140, chimney + 20, 6), lin_paint(-70, 0, 70, 0, ["#7C8AA0", "#C2CCD9", "#5B6B82"], [0.0, 0.4, 1.0], a))
        if coat > 0.01:
            c.drawRRect(rr(-58, -104 - chimney, 116, chimney, 4), P("#92400E", 0.75 * clamp(coat) * a))
    cano = skia.Path()
    cano.moveTo(-300, 0)
    cano.lineTo(300, 0)
    cano.lineTo(120, -120)
    cano.lineTo(-120, -120)
    cano.close()
    c.drawPath(cano, lin_paint(0, -120, 0, 0, ["#CBD5E1", "#7C8AA0"], None, a))
    c.drawPath(cano, P("#0F172A", 0.55 * a, stroke=3))
    c.drawRRect(rr(-300, -8, 600, 16, 8), P("#52607A", a))
    if grille > 0.01:                                           # the air outlet of a ductless hood: slots on the canopy top
        for i in range(5):
            c.drawRRect(rr(-96 + i * 40, -132, 24, 10, 4), P("#0F172A", 0.8 * grille * a))
    if lit > 0.01:
        c.drawRRect(rr(-190, 4, 380, 8, 4), P("#FDE68A", 0.85 * a * lit))
        add_glow(c, 0, 20, 200, "#FDE68A", 0.12 * lit * a)
    c.restore()


def stove(c, x, y, s=1.0, a=1.0, t=0.0, flame=1.0, lid=0.0):
    """The cooktop with a pot; (x, y) = the top of the cooktop; 420 wide at s = 1."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-210, 0, 420, 130, 10), lin_paint(0, 0, 0, 130, ["#3B4766", "#232B44"], None, a))
    c.drawRRect(rr(-210, -12, 420, 22, 8), P("#0B1020", a))
    for i, fx in enumerate((-60, -20, 20, 60)):
        h = (22 + 9 * math.sin(t * 13 + i * 1.9)) * flame
        if h > 1:
            fp = skia.Path()
            fp.moveTo(fx - 10, -12)
            fp.quadTo(fx - 4, -12 - h * 0.6, fx, -12 - h)
            fp.quadTo(fx + 4, -12 - h * 0.6, fx + 10, -12)
            fp.close()
            c.drawPath(fp, P("#60A5FA", 0.95 * a))
    c.drawRRect(rr(-100, -118, 200, 100, 16), lin_paint(0, -118, 0, -18, ["#94A3B8", "#718096", "#46536A"], None, a))
    c.drawRRect(rr(-108, -134 - 8 * lid, 216, 20, 10), P("#8A99AE", a))
    c.drawRRect(rr(-126, -92, 26, 12, 6), P("#334155", a))
    c.drawRRect(rr(100, -92, 26, 12, 6), P("#334155", a))
    c.drawCircle(0, -146 - 8 * lid, 9, P("#334155", a))
    c.restore()


def fan_icon(c, x, y, r, ang=0.0, a=1.0, gunk=0.0):
    """A four-blade fan in a round housing; gunk 0..1 turns the blades brown."""
    if a <= 0.01 or r <= 1:
        return
    c.save()
    c.translate(x, y)
    c.drawCircle(0, 0, r * 1.1, P("#0B1020", 0.9 * a))
    for k in range(4):
        c.save()
        c.rotate(math.degrees(ang) + 90 * k)
        bl = skia.Path()
        bl.moveTo(0, 0)
        bl.cubicTo(r * 0.2, -r * 0.25, r * 0.95, -r * 0.4, r * 0.95, 0)
        bl.cubicTo(r * 0.9, r * 0.3, r * 0.3, r * 0.25, 0, 0)
        c.drawPath(bl, P(mix("#CBD5E1", "#92400E", clamp(gunk)), a))
        c.drawPath(bl, P("#0F172A", 0.5 * a, stroke=2))
        c.restore()
    c.drawCircle(0, 0, r * 0.17, P("#334155", a))
    c.restore()


def charcoal_pad(c, x, y, w, h, a=1.0, glow=0.0, worn=0.0, seed=5):
    """A charcoal filter: a black block with grains; worn 0..1 greys it."""
    if a <= 0.01:
        return
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 12), lin_paint(0, y - h / 2, 0, y + h / 2, [mix("#1F2937", "#6B7280", worn), "#0B0F19"], None, a))
    c.drawRRect(rr(x - w / 2, y - h / 2, w, h, 12), P("#94A3B8", 0.8 * a, stroke=3))
    rng = random.Random(seed)
    for _ in range(int(w * h / 330)):
        gx, gy = x + rng.uniform(-w / 2 + 10, w / 2 - 10), y + rng.uniform(-h / 2 + 8, h / 2 - 8)
        c.drawCircle(gx, gy, rng.uniform(1.6, 3.4), P(rng.choice(["#374151", "#4B5563", "#111827"]), 0.95 * a))
    if glow > 0.01:
        add_glow(c, x, y, max(w, h) * 0.8, "#7DD3FC", 0.5 * glow * a)


def tap_icon(c, x, y, s=1.0, a=1.0):
    """A water tap whose spout points down; (x, y) = where the water leaves."""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-14, -150, 28, 90, 6), P("#94A3B8", a))
    c.drawRRect(rr(-60, -170, 100, 36, 14), P("#CBD5E1", a))
    c.drawRRect(rr(-14, -70, 28, 56, 8), P("#CBD5E1", a))
    c.drawRRect(rr(-22, -22, 44, 22, 8), P("#94A3B8", a))
    c.restore()


def ups_icon(c, x, y, s=1.0, a=1.0, t=0.0):
    """A little UPS box (a battery on its front and a green light); (x, y) = on the counter under the middle; 300 wide."""
    if a <= 0.01 or s <= 0.01:
        return
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.drawRRect(rr(-150, -170, 300, 170, 18), lin_paint(0, -170, 0, 0, ["#475569", "#1E293B"], None, a))
    c.drawRRect(rr(-150, -170, 300, 170, 18), P("#94A3B8", 0.8 * a, stroke=3))
    c.drawRRect(rr(-110, -140, 150, 80, 12), P("#0F172A", a))
    c.drawRRect(rr(-96, -126, 112, 52, 8), P("#34D399", 0.95 * a, stroke=4))
    c.drawRRect(rr(16, -108, 10, 16, 3), P("#34D399", a))
    for i in range(3):
        c.drawRRect(rr(-86 + i * 34, -118, 26, 36, 4), P("#34D399", a))
    add_glow(c, 0, -100, 120, "#34D399", 0.25 * a * (0.7 + 0.3 * math.sin(t * 5)))
    for i in range(2):
        c.drawRRect(rr(70 + i * 38, -128, 28, 40, 6), P("#0B1020", a))
    c.drawCircle(-124, -34, 7, P("#34D399", a))
    c.restore()


def house_frame(c, x0, x1, y_floor, y_roof, a=1.0):
    """A flat-roofed house in section: walls, the roof slab and the ground."""
    c.drawRect(R(x0, y_roof, x1 - x0, y_floor - y_roof), P("#2B3355", a))
    c.drawRect(R(x0 - 18, y_roof - 26, x1 - x0 + 36, 30), P("#475569", a))
    c.drawRect(R(x0 - 18, y_floor, x1 - x0 + 36, 1200 - y_floor), P("#1F2937", a))
    c.drawRect(R(x0 - 6, y_roof, 12, y_floor - y_roof), P("#64748B", a))
    c.drawRect(R(x1 - 6, y_roof, 12, y_floor - y_roof), P("#64748B", a))


# ---------------------------------------------------------------------------------------------- the episode
class RangeHood(Mix, EpisodeV2):
    BUILD_NO = 169
    LOOK = 3
    FIRST_SET = "kitchen"
    CLEAR = "#070B1F"
    STAT_Y = 440
    COVER_T = ("closer", 0.55)
    STAT_XS = ((300, 780), (780, 300))
    STAT_KEYS = ("s1", "s2")
    STAT_W = 430
    TITLE = {"en": "RANGE HOOD", "ar_sa": "شفّاط مطبخ"}
    EMPH = {"en": ["HOODS", "BACK", "SMOKE", "STEAM", "FAN", "GREASE", "CLOG", "MESH", "DIRTY", "DUCT", "DUCTLESS", "CHARCOAL", "REPLACE",
                   "SIX", "HEAT", "BATH", "UPS", "FOLLOW", "CONGRATS", "YOURSELF"],
            "ar_sa": [arabic.norm_ar(w_) for w_ in ["شفاطات", "ترجع", "دخان", "بخار", "مروحة", "الدهن", "يوسخ", "شبك", "مليان", "ماسورة", "فحم",
                                                    "نغيره", "ستة", "الحرارة", "يغسله", "اليو", "تابعنا", "مبروك", "بنفسك", "الدخان", "دخانك"]]}
    KEYS = {"ar_sa": {
        ("hook", "HOODS"): "شفاطات", ("hook", "BACK"): "ترجع", ("hook", "KITCHEN"): "لنفس",
        ("break1", "SMOKE"): "دخان", ("break1", "STEAM"): "بخار", ("break1", "WHERE"): "وين",
        ("fix1", "HOOD"): "غطاء", ("fix1", "STOVE"): "الموقد", ("fix1", "FAN"): "مروحة", ("fix1", "PULLS"): "تسحب",
        ("break2", "GREASE"): "الدهن", ("break2", "CLOG"): "يوسخ", ("break2", "PIPES"): "المواسير",
        ("fix2", "MESH"): "شبك", ("fix2", "CATCHES"): "يمسك", ("fix2", "WASH"): "تغسله",
        ("break3", "THROUGH"): "يعدي", ("break3", "DIRTY"): "مليان",
        ("fix3", "DUCT"): "ماسورة", ("fix3", "CEILING"): "السقف", ("fix3", "HOUSE"): "البيت",
        ("break4", "KITCHENS"): "المطابخ", ("break4", "DUCT"): "ماسورة",
        ("fix4", "DUCTLESS"): "نمرر", ("fix4", "CHARCOAL"): "فحم", ("fix4", "BACK"): "نرجعه", ("fix4", "WASHED"): "ينغسل",
        ("fix4", "REPLACE"): "نغيره",
        ("cta", "FOLLOW"): "تابعنا", ("cta", "UPS"): "اليو",
        ("reveal", "SMOKE"): "الدخان", ("reveal", "DUCT"): "الماسورة", ("reveal", "DUCTLESS"): "بلا", ("reveal", "CLEANS"): "نظيف",
        ("reveal", "BACK"): "يرجع",
        ("stat", "SIX"): "ستة", ("stat", "HEAT"): "الحرارة",
        ("closer", "CONGRATS"): "مبروك",
        ("tag", "SMOKE"): "دخانك", ("tag", "BATH"): "يغسله", ("tag", "BACK"): "يرجعه"}}
    TEXT = {"en": {"follow": ("FOLLOW", "next: a UPS"),
                   "stat": [("6", "MONTHS AT MOST FOR CHARCOAL"), ("HEAT", "STAYS IN YOUR KITCHEN")],
                   "L": {"name": "RANGE HOOD", "hookc": "THE AIR COMES BACK", "backc": "STRAIGHT INTO THE KITCHEN",
                         "smokec": "COOKING MAKES SMOKE AND STEAM", "wherec": "WHERE DOES IT GO?",
                         "hoodc": "A HOOD OVER THE STOVE", "fanc": "A FAN PULLS THE AIR UP",
                         "greasec": "GREASE RIDES WITH THE AIR", "clogc": "IT CLOGS THE FAN AND PIPES",
                         "meshc": "A METAL MESH FILTER", "catchc": "IT CATCHES THE GREASE", "washc": "WASH IT OFTEN",
                         "thruc": "SOME AIR GETS THROUGH", "dirtyc": "AND IT IS STILL DIRTY",
                         "ductc": "A DUCT CARRIES IT OUT", "housec": "OUT OF THE HOUSE",
                         "flatc": "SOME KITCHENS HAVE NO WAY OUT", "noductc": "NO ROOM FOR A DUCT",
                         "dlc": "A DUCTLESS HOOD", "charc": "THE AIR GOES THROUGH CHARCOAL", "bkc": "THEN IT GOES BACK",
                         "replc": "CHARCOAL: REPLACE, NEVER WASH",
                         "rv1": "DUCT: THE SMOKE GOES OUT", "rv2": "DUCTLESS: THE AIR COMES BACK",
                         "tag1": "THE SMOKE GETS A BATH", "tag2": "THEN IT COMES BACK",
                         "u_duct": "DUCT", "u_nod": "NO DUCT", "u_mo": "MONTHS", "u_cl": "CHARCOAL"}},
            "ar_sa": {"follow": ("تابعنا", "الجاي: يو بي إس"),
                      "stat": [("6", "شهور: أقصى عمر للفحم"), ("حرارة", "تبقى في مطبخك")],
                      "L": {"name": "شفّاط مطبخ", "hookc": "الهوا يرجع", "backc": "لنفس المطبخ",
                            "smokec": "الطبخ يطلّع دخان وبخار", "wherec": "وين يروح؟",
                            "hoodc": "غطاء فوق الموقد", "fanc": "مروحة تسحب الهوا لفوق",
                            "greasec": "الدهن يمشي مع الهوا", "clogc": "يوسّخ المروحة والمواسير",
                            "meshc": "فلتر معدني شبك", "catchc": "يمسك الدهن", "washc": "تغسله كل شوي",
                            "thruc": "شوي هوا يعدّي", "dirtyc": "ولسّا مليان دخان",
                            "ductc": "ماسورة تطلّعه", "housec": "لبرّا البيت",
                            "flatc": "بعض المطابخ ما لها مخرج", "noductc": "ما تنفع ماسورة",
                            "dlc": "شفّاط بلا ماسورة", "charc": "الهوا يمرّ على فحم", "bkc": "وبعدين يرجع",
                            "replc": "الفحم نغيّره ولا نغسله",
                            "rv1": "بماسورة: الدخان يطلع", "rv2": "بلا ماسورة: الهوا يرجع",
                            "tag1": "الدخان ياخذ حمّام", "tag2": "وبعدين يرجع",
                            "u_duct": "ماسورة", "u_nod": "بلا ماسورة", "u_mo": "شهور", "u_cl": "فحم"}}}

    # ------------------------------------------------------------------ timing
    def _tracks(self):
        s, e, T = self.tl.s, self.tl.e, self.T
        self.anchors({
            "hoods": ("hook", "HOODS", 0.3), "back0": ("hook", "BACK", 0.65), "kitchen0": ("hook", "KITCHEN", 0.9),
            "smoke1": ("break1", "SMOKE", 0.3), "steam1": ("break1", "STEAM", 0.45), "where": ("break1", "WHERE", 0.75),
            "hood1": ("fix1", "HOOD", 0.15), "stove1": ("fix1", "STOVE", 0.4), "fan1": ("fix1", "FAN", 0.6), "pulls": ("fix1", "PULLS", 0.8),
            "grease": ("break2", "GREASE", 0.2), "clog": ("break2", "CLOG", 0.6), "pipes": ("break2", "PIPES", 0.9),
            "mesh": ("fix2", "MESH", 0.2), "catch": ("fix2", "CATCHES", 0.45), "wash": ("fix2", "WASH", 0.8),
            "thru": ("break3", "THROUGH", 0.5), "dirty": ("break3", "DIRTY", 0.85),
            "duct": ("fix3", "DUCT", 0.12), "ceil": ("fix3", "CEILING", 0.65), "house": ("fix3", "HOUSE", 0.9),
            "kitchens": ("break4", "KITCHENS", 0.25), "noduct": ("break4", "DUCT", 0.9),
            "dl": ("fix4", "DUCTLESS", 0.1), "char": ("fix4", "CHARCOAL", 0.3), "back4": ("fix4", "BACK", 0.5),
            "washed": ("fix4", "WASHED", 0.7), "repl": ("fix4", "REPLACE", 0.92),
            "follow": ("cta", "FOLLOW", 0.1), "ups": ("cta", "UPS", 0.9),
            "smoke5": ("reveal", "SMOKE", 0.15), "duct5": ("reveal", "DUCT", 0.4), "dl5": ("reveal", "DUCTLESS", 0.6),
            "cleans": ("reveal", "CLEANS", 0.75), "back5": ("reveal", "BACK", 0.92),
            "n6": ("stat", "SIX", 0.3), "nheat": ("stat", "HEAT", 0.75),
            "cong2": ("closer", "CONGRATS", 0.16),
            "smoke6": ("tag", "SMOKE", 0.3), "bath6": ("tag", "BATH", 0.6), "back6": ("tag", "BACK", 0.9)})
        chain(T, ["hood1", "stove1", "fan1", "pulls"], 0.4)
        chain(T, ["mesh", "catch", "wash"], 0.5)
        chain(T, ["dl", "char", "back4", "washed", "repl"], 0.4)
        T["fix1end"] = min(T["pulls"] + 1.2, s("break2") - 0.5)
        T["fix2end"] = min(T["wash"] + 1.6, s("break3") - 0.5)
        T["fix3end"] = min(T["house"] + 1.2, s("break4") - 0.5)
        T["fix4end"] = min(T["repl"] + 1.4, e("fix4") - 0.2)
        T["s1"] = max(T["n6"], s("stat") + 1.0)
        T["s2"] = max(T["nheat"], T["s1"] + 1.8)
        for lab, ph, d in (("break1", "kitchen", 1), ("fix1", "hood", -1), ("fix2", "mesh", 1), ("fix3", "duct", -1),
                           ("fix4", "charcoal", 1), ("cta", "kitchen", -1), ("reveal", "charcoal", 1), ("stat", "stat", -1),
                           ("closer", "kitchen", 1), ("tag", "bath", -1)):
            self.cut(s(lab) - 0.12, ph, d)
        self.spans = [(T["where"], T["fix1end"]), (T["clog"], T["fix2end"]), (T["dirty"], T["fix3end"]), (T["noduct"], T["fix4end"])]
        self.shakes = [(T["where"] - 0.1, 0.3, 5), (T["pulls"], 0.3, 4), (T["clog"] - 0.1, 0.3, 5), (T["wash"], 0.3, 4),
                       (T["dirty"] - 0.1, 0.3, 5), (T["house"], 0.3, 4), (T["noduct"] - 0.1, 0.3, 5), (T["repl"], 0.3, 4),
                       (T["back5"], 0.3, 4), (T["s1"], 0.25, 4), (T["s2"], 0.25, 4), (T["back6"], 0.3, 5), (s("closer") + 0.2, 0.35, 6)]

    # ------------------------------------------------------------------ pieces shared by sets
    def _room(self, c, t, wall=("#2A3152", "#1C2240"), counter=True):
        """The glass panel with a kitchen wall and a counter."""
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 1200, [wall[0], wall[1]], None, 0.92))
        tile_wall(c, 50, 560, 980, CY - 560, 70)
        if counter:
            c.drawRect(R(50, CY, 980, 1200 - CY), lin_paint(0, CY, 0, 1200, ["#3B4766", "#232B44"]))
            c.drawRect(R(50, CY - 8, 980, 12), P("#64748B"))
        c.restore()

    def _begin(self, c, t, ph, allowed, light=(540, 780)):
        if ph not in allowed:
            ph = allowed[0]
        self.post.light, self.post.rays, self.post.dust = light, 0.3, 0.4
        self.bg(c, t)
        self.view(c, self.cam_for(ph, t))
        return ph

    def _end(self, c):
        c.restore()
        c.restore()
        self.foot(c)

    # ------------------------------------------------------------------ set: kitchen (hook, break1, cta, closer)
    def draw_kitchen(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("hook", "break1", "cta", "closer"))
        self._room(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "hook":
            k = e_back(prog(t, s("hook") + 0.0, s("hook") + 0.5))
            stove(c, 540, CY, 1.0, t=t)
            hood_shell(c, 540, 830 - (1 - k) * 260, 1.0, a=1.0, lit=1.0)
            stream(c, [(540, 940), (540, 860), (540, 760)], t, n=6, speed=0.32, r0=22, r1=40, a=0.8, on=prog(t, s("hook") + 0.3, s("hook") + 0.7))
            kb = prog(t, T["back0"] - 0.1, T["back0"] + 0.7)
            pts_b = [(640, 770), (800, 740), (900, 830), (900, 960), (790, 1040)]
            stream(c, pts_b, t, n=7, speed=0.3, r0=24, r1=40, a=0.7, on=kb, k0=3)
            arrow_path(c, pts_b, kb, GOLD, 0.95, w=7, dash=(16, 12), t=t)
        elif ph == "break1":
            stove(c, 540, CY, 1.0, t=t)
            tb = s("break1")
            on = prog(t, tb + 0.15, tb + 0.6)
            stream(c, [(540, 940), (540, 780), (540, 640)], t, n=8, speed=0.3, r0=24, r1=60, a=0.85, on=on)
            hz = prog(t, T["smoke1"], T["where"])                       # smoke and steam spread under the ceiling and fill the room
            for i, (hx, hy, hr) in enumerate(((300, 640, 130), (460, 620, 150), (620, 625, 150), (780, 640, 140), (900, 680, 120),
                                              (230, 760, 110), (860, 800, 110), (400, 760, 120), (700, 770, 120))):
                puff(c, hx + 14 * math.sin(t * 0.8 + i), hy + 8 * math.cos(t * 0.7 + i), hr * (0.6 + 0.4 * hz), SMK, 0.5 * hz, k=i, rot=i * 33)
            stream(c, [(560, 1000), (700, 940), (880, 900)], t, n=5, speed=0.22, r0=20, r1=50, col="#E2E8F0", a=0.5, on=prog(t, T["steam1"], T["steam1"] + 0.5), k0=2)
            self.q(c, t, T["where"], 820, 850, 190)
        elif ph == "cta":
            k = e_back(prog(t, s("cta") - 0.1, s("cta") + 0.4))
            ups_icon(c, 540, CY - 2, 1.5 * k, a=min(1.0, k * 1.5), t=t)
            for i in range(3):                                          # a ping from the UPS: a teaser for the next build
                u = prog(t, T["ups"] - 0.1 + 0.28 * i, T["ups"] + 0.9 + 0.28 * i)
                if 0.0 < u < 1.0:
                    c.drawCircle(540, 900, lerp(80, 360, e_out(u)), P("#34D399", 0.8 * (1 - u), stroke=6))
        else:                                                           # closer: the finished hood over the stove
            stove(c, 540, CY, 1.0, t=t)
            hood_shell(c, 540, 830, 1.0, a=1.0, lit=1.0)
            stream(c, [(540, 940), (540, 860), (540, 770)], t, n=6, speed=0.32, r0=22, r1=40, a=0.8)
            for dx, dy, ss_, ph_ in ((-420, -120, 1.0, 0.0), (400, -150, 0.8, 1.7), (-380, 160, 0.7, 3.1), (430, 150, 0.9, 2.2)):
                star4(c, 540 + dx, 860 + dy, ss_ * (0.8 + 0.2 * math.sin(t * 4 + ph_)), 0.9)
        self._end(c)

    def ui_kitchen(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "hook":
            self.seq([("hookc", s("hook") + 0.1, CYAN, 48), ("backc", T["back0"] - 0.1, GOLD, 44)], s("break1") - 0.1)
        elif ph == "break1":
            self.seq([("smokec", s("break1") + 0.1, CYAN, 46), ("wherec", T["where"] - 0.15, WARN, 46)], s("fix1") - 0.1)
            self.badge("alert", T["where"], s("fix1") - 0.2, x=950, y=520)
            self.red(T["where"], 1.0)
        elif ph == "closer":
            self.chipf("name", s("closer") + 0.2, self.duration + 1, accent=HILITE, size=64)

    # ------------------------------------------------------------------ set: hood (fix1, break2)
    def draw_hood(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix1", "break2"))
        self._room(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        gr = prog(t, T["grease"], T["grease"] + 0.4)
        gunk = prog(t, T["clog"], T["pipes"] + 1.0)
        k = e_back(prog(t, T["hood1"] - 0.1, T["hood1"] + 0.45))
        fl = prog(t, T["stove1"] - 0.1, T["stove1"] + 0.3)
        stove(c, 540, CY, 0.9, t=t, flame=max(0.5, fl))
        if fl > 0.01 and 0.0 < prog(t, T["stove1"], T["stove1"] + 0.7) < 1.0:
            u = prog(t, T["stove1"], T["stove1"] + 0.7)
            c.drawCircle(540, 960, lerp(60, 180, e_out(u)), P(GOLD, 0.7 * (1 - u), stroke=6))
        yh = 860 - (1 - k) * 280
        hood_shell(c, 540, yh, 1.0, a=min(1.0, k * 1.5), lit=1.0, chimney=170, coat=prog(t, T["pipes"] - 0.3, T["pipes"] + 1.0))
        kf = e_back(prog(t, T["fan1"] - 0.1, T["fan1"] + 0.4))
        if kf > 0.01:                                                    # a round window in the canopy: the fan inside
            wy = yh - 62
            c.drawCircle(540, wy, 84 * kf, P("#0B1020", 0.95))
            c.drawCircle(540, wy, 84 * kf, P("#CBD5E1", 0.9, stroke=6))
            ang = 7.0 * (t - T["fan1"]) - 5.6 * ramp_int(t, T["clog"], T["clog"] + 2.0)
            fan_icon(c, 540, wy, 66 * kf, ang, a=clamp(kf), gunk=gunk)
        pl = prog(t, T["pulls"] - 0.2, T["pulls"] + 0.4)
        air_in = [(540, 960), (540, 900), (540, 860)]
        air_up = [(540, yh - 140), (540, yh - 200), (540, yh - 280)]
        stream(c, air_in, t, n=5, speed=0.34, r0=20, r1=34, a=0.75, on=pl)
        stream(c, air_up, t, n=4, speed=0.34, r0=18, r1=26, a=0.55, on=pl, k0=2)
        if pl > 0.01:
            arrow(c, 410, 980, 410, 900, CYAN, 0.9 * pl, w=6, head=16)
            arrow(c, 670, 980, 670, 900, CYAN, 0.9 * pl, w=6, head=16)
        beads(c, air_in + [(540, 780)], t, n=8, speed=0.5, r=7, col=GRS, on=gr, glow=0.4)
        beads(c, air_up, t, n=6, speed=0.5, r=6, col=GRS, on=gr, glow=0.3)
        self._end(c)

    def ui_hood(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix1":
            self.seq([("hoodc", s("fix1") + 0.1, CYAN, 46), ("fanc", T["fan1"] - 0.2, GOLD, 46)], s("break2") - 0.1)
            self.badge("check", T["fix1end"], s("break2") - 0.15, x=950, y=520)
        else:
            self.seq([("greasec", s("break2") + 0.1, CYAN, 46), ("clogc", T["clog"] - 0.2, WARN, 44)], s("fix2") - 0.1)
            self.badge("alert", T["clog"], s("fix2") - 0.2, x=950, y=520)
            self.red(T["clog"], 1.0)

    # ------------------------------------------------------------------ set: mesh (fix2, break3)
    def draw_mesh(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix2", "break3"))
        self._room(c, t, counter=False)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        yb = 880
        k = e_back(prog(t, T["mesh"] - 0.1, T["mesh"] + 0.45))
        fan_icon(c, 540, 690, 70, 5.0 * t, a=0.75)
        c.drawRRect(rr(380, 600, 320, 200, 20), P("#94A3B8", 0.35, stroke=4))
        x0 = lerp(-760, 160, k)
        if k > 0.01:                                                      # the mesh: a steel strip with rows of holes
            c.drawRRect(rr(x0, yb - 22, 760, 44, 10), lin_paint(0, yb - 22, 0, yb + 22, ["#E5EAF1", "#8FA0B5", "#5B6B82"], None, 1.0))
            c.drawRRect(rr(x0, yb - 22, 760, 44, 10), P("#0F172A", 0.6, stroke=3))
            for i in range(21):
                c.drawRRect(rr(x0 + 14 + i * 35.5, yb - 10, 20, 20, 5), P("#0B1020", 0.95))
        # the stuff from the stove: smoke and grease come up from below
        sm = prog(t, T["mesh"] + 0.1, T["mesh"] + 0.6)
        stream(c, [(540, 1150), (540, 1000), (540, 930)], t, n=5, speed=0.3, r0=26, r1=44, a=0.7, on=sm)
        wsh = prog(t, T["wash"], T["wash"] + 0.4)
        stick = 1.0 - prog(t, T["wash"] + 0.3, T["wash"] + 1.5)
        for i in range(9 if ph == "fix2" else 0):                         # the grease drops hit the mesh and stay on it
            gx = 230 + 78 * i
            tl_ = T["catch"] - 0.9 + 0.2 * i
            u = prog(t, tl_, tl_ + 0.7)
            if 0.0 < u < 1.0:
                yy = lerp(1120, yb + 26, e_in(u))
                c.drawCircle(gx, yy, 8, P(GRS, 0.95))
                c.drawCircle(gx - 3, yy - 3, 3, P("#FFFFFF", 0.5))
            elif u >= 1.0 and stick > 0.01 and k > 0.9:
                c.drawCircle(gx, yb + 26, (7 + 8 * min(1.0, (t - tl_ - 0.7) * 3)) * stick, P(GRS, 0.95 * stick))
        if ph == "fix2":
            kt = e_back(prog(t, T["wash"] - 0.2, T["wash"] + 0.3))
            if kt > 0.01:                                                 # a tap washes the mesh
                tap_icon(c, 330, 690, 1.0 * kt, a=clamp(kt * 1.5))
                beads(c, [(330, 700), (330, yb - 28)], t, n=4, speed=0.9, r=7, col=WTR, on=wsh, glow=0.3)
                beads(c, [(330, yb + 26), (330, 1090)], t, n=3, speed=0.7, r=6, col=WTR, on=wsh * (0.4 + 0.6 * (1 - stick)), glow=0.2)
        else:
            th = prog(t, T["thru"] - 0.1, T["thru"] + 0.4)
            dr = prog(t, T["dirty"] - 0.3, T["dirty"] + 0.4)
            stream(c, [(540, 880), (540, 800), (540, 760)], t, n=4, speed=0.3, r0=26, r1=36, a=0.7, on=th, k0=3)
            for i, (hx, hy, hr) in enumerate(((330, 780, 100), (750, 790, 100), (540, 640, 90))):
                puff(c, hx, hy + 6 * math.sin(t + i), hr * (0.5 + 0.5 * dr), SMK, 0.5 * dr, k=i + 1, rot=i * 61)
            beads(c, [(540, 940), (540, 820), (540, 760)], t, n=7, speed=0.5, r=6, col="#6B7280", on=th, glow=0.0)
            for i, xx in enumerate((380, 540, 700)):
                kk = e_back(prog(t, T["dirty"] + 0.1 * i, T["dirty"] + 0.4 + 0.1 * i))
                if kk > 0.01:
                    text(c, "!", xx, 780 + 8 * math.sin(t * 9 + i), 70 * kk, WARN, "Poppins-Black", a=clamp(kk), stroke_color="#0B0B0B", stroke_w=8)
        self._end(c)

    def ui_mesh(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix2":
            self.seq([("meshc", s("fix2") + 0.1, CYAN, 46), ("catchc", T["catch"] - 0.2, GOLD, 46), ("washc", T["wash"] - 0.1, GOOD, 46)],
                     s("break3") - 0.1)
            self.badge("check", T["fix2end"], s("break3") - 0.15, x=950, y=520)
        else:
            self.seq([("thruc", s("break3") + 0.1, CYAN, 46), ("dirtyc", T["dirty"] - 0.2, WARN, 46)], s("fix3") - 0.1)
            self.badge("alert", T["dirty"], s("fix3") - 0.2, x=950, y=520)
            self.red(T["dirty"], 1.0)

    # ------------------------------------------------------------------ set: duct (fix3, break4)
    def draw_duct(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix3", "break4"))
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        c.drawRect(R(50, 560, 980, 640), lin_paint(0, 560, 0, 900, ["#0F1838", "#25356B"]))
        c.drawCircle(900, 640, 34, P("#FEF3C7", 0.9))
        if ph == "fix3":
            house_frame(c, 130, 950, 1160, 760)
            c.drawRect(R(130, 800, 820, 14), P("#64748B"))                  # the ceiling
            c.drawRect(R(130, 1060, 820, 100), lin_paint(0, 1060, 0, 1160, ["#3B4766", "#232B44"]))
            c.drawRect(R(130, 1056, 820, 8), P("#64748B"))
            ytop = lerp(900, 690, e_out(prog(t, T["duct"] - 0.1, T["house"] - 0.2)))     # the duct grows up through the ceiling
            c.drawRRect(rr(306, ytop, 48, 900 - ytop, 5), lin_paint(306, 0, 354, 0, ["#8FA0B5", "#E5EAF1", "#6B7A90"], [0.0, 0.4, 1.0], 1.0))
            c.drawRRect(rr(292, ytop - 8, 76, 14, 5), P("#52607A", 1.0))
            stove(c, 330, 1056, 0.62, t=t)
            hood_shell(c, 330, 940, 0.5, lit=1.0, chimney=0)
            hit = prog(t, T["ceil"] - 0.05, T["ceil"] + 0.6)
            if 0.0 < hit < 1.0:
                c.drawCircle(330, 807, lerp(24, 90, e_out(hit)), P(CYAN, 0.8 * (1 - hit), stroke=6))
            on = prog(t, T["duct"] + 0.3, T["duct"] + 0.8)
            stream(c, [(330, 960), (330, 900), (330, min(880.0, ytop + 16))], t, n=5, speed=0.35, r0=14, r1=22, a=0.8, on=on)
            out = prog(t, T["house"] - 0.1, T["house"] + 0.4)
            stream(c, [(330, 690), (420, 640), (600, 600), (800, 590)], t, n=7, speed=0.28, r0=20, r1=60, a=0.8, on=out, k0=2)
            arrow_path(c, [(330, 690), (420, 640), (600, 600)], out, GOLD, 0.9, w=6, dash=(14, 10), t=t)
        else:                                                              # break4: a block of flats; a slab of concrete above the kitchen
            house_frame(c, 130, 950, 1160, 640)
            c.drawRect(R(130, 900, 820, 22), P("#94A3B8"))                  # the slab between our kitchen and the flat above
            for i in range(24):
                c.drawLine(130 + i * 36, 922, 130 + i * 36 - 16, 900, P("#64748B", 0.8, stroke=2))
            c.drawRect(R(130, 1060, 820, 100), lin_paint(0, 1060, 0, 1160, ["#3B4766", "#232B44"]))
            c.drawRect(R(130, 1056, 820, 8), P("#64748B"))
            for fx in (250, 480, 710):                                      # other flats: a window and a lamp
                c.drawRRect(rr(fx - 70, 690, 140, 110, 10), P("#FDE68A", 0.30))
                c.drawRRect(rr(fx - 70, 690, 140, 110, 10), P("#94A3B8", 0.6, stroke=3))
                c.drawRRect(rr(fx - 40, 760, 80, 40, 8), P("#475569", 0.9))
            c.drawLine(540, 830, 540, 900, P("#64748B", 1.0, stroke=4))
            stove(c, 330, 1056, 0.62, t=t)
            hood_shell(c, 330, 940, 0.5, lit=1.0, chimney=0)
            kk = prog(t, T["kitchens"] - 0.1, T["kitchens"] + 0.6)
            ghost = [(330, 890), (330, 860), (330, 780)]
            pth = P(CYAN, 0.9 * kk, stroke=8)
            pth.setPathEffect(skia.DashPathEffect.Make([14, 12], -t * 40))
            c.drawPath(path_of(ghost), pth)
            xk = e_back(prog(t, T["noduct"] - 0.05, T["noduct"] + 0.35))
            xmark(c, 330, 912, clamp(xk), 1.0, size=34, lw=14)
        self._end(c)

    def ui_duct(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix3":
            self.seq([("ductc", s("fix3") + 0.1, CYAN, 46), ("housec", T["house"] - 0.3, GOLD, 46)], s("break4") - 0.1)
            self.badge("check", T["fix3end"], s("break4") - 0.15, x=950, y=520)
        else:
            self.seq([("flatc", s("break4") + 0.1, CYAN, 44), ("noductc", T["noduct"] - 0.25, WARN, 46)], s("fix4") - 0.1)
            self.badge("alert", T["noduct"], s("fix4") - 0.2, x=950, y=520)
            self.red(T["noduct"], 1.0)

    # ------------------------------------------------------------------ set: charcoal (fix4, reveal)
    def _mini(self, c, t, x, kind, k, on_air, on_back, charcoal=0.0):
        """A small hood over a stove, kind "duct" (a pipe up and out) or "less" (a charcoal pad and the air going back)."""
        if k <= 0.01:
            return
        c.save()
        c.translate(x, 0)
        stove(c, 0, 1090, 0.62 * k, a=clamp(k * 1.5), t=t)
        hood_shell(c, 0, 930 - (1 - k) * 200, 0.62, a=clamp(k * 1.5), lit=1.0, chimney=0, grille=1.0 if kind == "less" else 0.0)
        if kind == "duct":
            c.drawRRect(rr(-26, 640, 52, 230, 5), lin_paint(-26, 0, 26, 0, ["#8FA0B5", "#E5EAF1", "#6B7A90"], [0.0, 0.4, 1.0], clamp(k)))
            stream(c, [(0, 1010), (0, 900), (0, 780), (0, 650)], t, n=6, speed=0.32, r0=14, r1=22, a=0.75, on=on_air)
            stream(c, [(0, 640), (80, 600), (200, 585)], t, n=4, speed=0.28, r0=20, r1=46, a=0.75, on=on_air, k0=2)
        else:
            charcoal_pad(c, 0, 905, 190, 34, a=clamp(k), glow=charcoal * (0.6 + 0.4 * math.sin(t * 6)))
            stream(c, [(0, 1010), (0, 940)], t, n=4, speed=0.34, r0=14, r1=22, a=0.75, on=on_air)
            pb = [(60, 840), (170, 800), (210, 880), (210, 990), (130, 1050)]
            stream(c, pb, t, n=5, speed=0.28, r0=16, r1=30, col="#E2E8F0", a=0.65, on=on_back, k0=4)
            arrow_path(c, pb, on_back, GOLD, 0.95, w=6, dash=(14, 10), t=t)
        c.restore()

    def draw_charcoal(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        ph = self._begin(c, t, self.phase(t), ("fix4", "reveal"))
        self._room(c, t)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        if ph == "fix4":
            k = e_back(prog(t, T["dl"] - 0.1, T["dl"] + 0.45))
            stove(c, 540, CY, 0.9, t=t)
            kc = e_back(prog(t, T["char"] - 0.1, T["char"] + 0.4))
            ghost = prog(t, T["char"] - 0.1, T["char"] + 0.3)
            u1, u2 = prog(t, T["repl"], T["repl"] + 0.45), prog(t, T["repl"] + 0.35, T["repl"] + 0.8)
            if kc > 0.01 and u1 < 1.0:                                     # the pad inside the canopy (a worn one leaves on a swap)
                charcoal_pad(c, 540 + 560 * e_in(u1), 845, 300 * kc, 40 * kc, a=clamp(kc) * (1 - u1),
                             glow=(0.5 + 0.5 * math.sin(t * 6)) * (1 - u1), worn=0.6 * u1)
            if u2 > 0.01:
                charcoal_pad(c, 540 - 560 * (1 - e_out(u2)), 845, 300, 40, a=1.0, glow=0.7 * u2, seed=9)
            hood_shell(c, 540, 900 - (1 - k) * 260, 1.0, a=min(1.0, k * 1.5) * (1 - 0.55 * ghost), lit=1.0, chimney=0, grille=1.0)
            pl = prog(t, T["char"] + 0.2, T["char"] + 0.6)
            stream(c, [(540, 950), (540, 900), (540, 800)], t, n=5, speed=0.32, r0=20, r1=30, a=0.8, on=pl)
            kb = prog(t, T["back4"] - 0.1, T["back4"] + 0.6)
            pb = [(560, 770), (720, 700), (880, 740), (930, 860), (900, 980), (790, 1050)]
            stream(c, pb, t, n=6, speed=0.28, r0=20, r1=34, col="#E2E8F0", a=0.65, on=kb, k0=3)
            arrow_path(c, pb, kb, GOLD, 0.95, w=7, dash=(16, 12), t=t)
            kw = e_back(prog(t, T["washed"] - 0.2, T["washed"] + 0.3))
            if kw > 0.01 and u1 < 0.5:                                    # a tap over the hood: water that does not help
                tap_icon(c, 330, 740, 0.9 * kw, a=clamp(kw * 1.5))
                beads(c, [(330, 750), (330, 830)], t, n=3, speed=0.8, r=7, col=WTR, on=kw * (1 - u1), glow=0.3)
                xmark(c, 330, 800, clamp(e_back(prog(t, T["washed"] + 0.2, T["washed"] + 0.6))), 1.0, size=26, lw=12)
        else:                                                              # reveal: a duct against a ductless hood
            xl, xr = (300, 780) if not self.rtl else (780, 300)
            kd = e_back(prog(t, s("reveal") + 0.0, s("reveal") + 0.5))
            self._mini(c, t, xl, "duct", kd, prog(t, T["smoke5"] - 0.1, T["smoke5"] + 0.4), 0.0)
            kl = e_back(prog(t, T["dl5"] - 0.15, T["dl5"] + 0.45))
            self._mini(c, t, xr, "less", kl, prog(t, T["dl5"], T["dl5"] + 0.4), prog(t, T["back5"] - 0.1, T["back5"] + 0.6),
                       charcoal=prog(t, T["cleans"] - 0.1, T["cleans"] + 0.4))
            for xx, key, kk_, col in ((xl, "u_duct", kd, CYAN), (xr, "u_nod", kl, GOLD)):
                if kk_ > 0.05:
                    self.say(c, key, xx, 1160, 34 * min(1.0, kk_), col, a=clamp(kk_))
        self._end(c)

    def ui_charcoal(self, c, t, tw):
        T, s = self.T, self.tl.s
        ph = self.phase(tw)
        if ph == "fix4":
            self.seq([("dlc", s("fix4") + 0.1, CYAN, 46), ("charc", T["char"] - 0.2, GOLD, 44), ("bkc", T["back4"] - 0.1, GOLD, 44),
                      ("replc", T["washed"] - 0.1, GOOD, 44)], s("cta") - 0.12)
            self.badge("check", T["fix4end"], s("cta") - 0.2, x=950, y=520)
        else:
            self.seq([("rv1", s("reveal") + 0.1, CYAN, 44), ("rv2", T["dl5"] - 0.25, GOLD, 40)], s("stat") - 0.1)
            self.badge("check", T["back5"] + 0.9, s("stat") - 0.2, x=950, y=520)

    # ------------------------------------------------------------------ set: stat
    def draw_stat(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 900), 0.3, 0.4
        self.bg(c, t, 0.7)
        self.view(c, self.cam_for("stat", t))
        glass(c, *PANEL, r=28)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        x1, x2 = (300, 780) if not self.rtl else (780, 300)
        k1 = e_back(prog(t, T["s1"] - 0.1, T["s1"] + 0.4))
        if k1 > 0.01:                                                      # a charcoal pad and six month tiles; the last one is the swap
            charcoal_pad(c, x1, 800, 380 * k1, 96 * k1, a=clamp(k1 * 1.5), glow=0.0, worn=prog(t, T["s1"], T["s1"] + 3.0) * 0.8)
            for i in range(6):
                kt = e_back(prog(t, T["s1"] + 0.15 * i, T["s1"] + 0.5 + 0.15 * i))
                if kt > 0.01:
                    tx = x1 - 190 + i * 76
                    last = i == 5
                    c.drawRRect(rr(tx - 31, 940 - 31 * kt, 62, 62 * kt, 11), P(WARN if last else "#CBD5E1", 0.95))
                    text(c, str(i + 1), tx, 940 + 13 * kt, 36 * kt, "#0B0B0B", "Poppins-Black", a=clamp(kt))
            self.say(c, "u_mo", x1, 1050, 38 * k1, "#E2E8F0", a=clamp(k1))
        k2 = e_back(prog(t, T["s2"] - 0.1, T["s2"] + 0.4))
        if k2 > 0.01:                                                      # steam and heat stay in the room
            c.drawRRect(rr(x2 - 190, 690, 380, 430, 20), P("#FB923C", 0.12 * clamp(k2)))
            c.drawRRect(rr(x2 - 190, 690, 380, 430, 20), P("#94A3B8", 0.6 * clamp(k2), stroke=4))
            for i in range(4):
                wv = skia.Path()
                bx = x2 - 120 + i * 80
                wv.moveTo(bx, 1060)
                for yy in range(1060, 760, -12):
                    wv.lineTo(bx + 14 * math.sin((yy - t * 90) / 26 + i), yy)
                c.drawPath(wv, P("#FB923C", 0.8 * clamp(k2), stroke=7))
            stream(c, [(x2, 1060), (x2 - 30, 900), (x2 + 20, 760)], t, n=5, speed=0.25, r0=22, r1=46, col="#E2E8F0", a=0.5, on=k2, k0=2)
        self._end(c)

    # ------------------------------------------------------------------ set: bath (tag)
    def draw_bath(self, c, t):
        T, s, e = self.T, self.tl.s, self.tl.e
        self.post.light, self.post.rays, self.post.dust = (540, 780), 0.3, 0.4
        self.bg(c, t, 0.6)
        self.view(c, self.cam_for("tag", t))
        self._room(c, t, wall=("#2E3A5E", "#1E2848"), counter=False)
        c.save()
        c.clipRRect(rr(*PANEL, 28), doAntiAlias=True)
        c.drawRect(R(50, 1130, 980, 70), P("#1F2937"))
        # a bathtub on four feet; the cloud sits inside it, behind the front wall
        for fx in (300, 780):
            c.drawRRect(rr(fx - 16, 1100, 32, 40, 8), P("#94A3B8"))
        c.drawRRect(rr(240, 925, 600, 70, 34), P("#94A3B8"))
        kcl = e_back(prog(t, T["smoke6"] - 0.15, T["smoke6"] + 0.4))
        dn = e_io(prog(t, T["bath6"] - 0.2, T["bath6"] + 0.7))            # the smoke sinks into the tub
        up = e_io(prog(t, T["back6"] - 0.2, T["back6"] + 0.8))           # and floats back out
        cy = lerp(730, 960, dn) - 230 * up + 6 * math.sin(t * 2)
        cx = lerp(540, 850, up)
        col = mix(SMK, "#E5E7EB", dn * (1 - up))
        if kcl > 0.01:
            cloud_blob(c, cx, cy, 1.6 * kcl, col, a=clamp(kcl * 1.5), t=t)
            face(c, cx, cy + 6, 1.8 * kcl, a=clamp(kcl), blink_t=t, mood="smile" if 0.3 < dn < 1.0 and up < 0.3 else "worry")
            if dn > 0.3 and up < 0.2:                                      # a shower cap on the smoke, for the joke
                c.drawArc(R(cx - 62, cy - 104, 124, 84), 180, 180, True, P("#F9A8D4", 0.95 * clamp(dn)))
        c.drawRRect(rr(230, 985, 620, 130, 50), lin_paint(0, 985, 0, 1115, ["#CBD5E1", "#94A3B8"], None, 1.0))
        c.drawRRect(rr(230, 985, 620, 130, 50), P("#94A3B8", 0.8, stroke=4))
        bubble_bath(c, 250, 990, 580, t, a=clamp(dn * 1.2))
        duck(c, 740, 982, 0.8 * dn, a=clamp(dn * 1.5))
        self._end(c)

    def ui_bath(self, c, t, tw):
        T, s = self.T, self.tl.s
        self.seq([("tag1", s("tag") + 0.1, GOLD, 48), ("tag2", T["back6"] - 0.3, GOOD, 48)], self.duration + 1)

    # ------------------------------------------------------------------ sound
    def sfx_events(self):
        T, s, e = self.T, self.tl.s, self.tl.e
        ev = [(0.05, sfx.sparkle(1.0, 9, 3), -10), (0.1, sfx.pop(4), -6), (T["hoods"], sfx.pop(5), -8), (T["back0"], sfx.whoosh(0.5, True, 6), -8)]
        ev += [(s("break1") - 0.12, sfx.whoosh(0.45, True, 24), -6), (T["smoke1"], sfx.hiss(0.6, 25), -12), (T["steam1"], sfx.hiss(0.6, 26), -12),
               (T["where"], sfx.womp(), -10), (T["where"] + 0.1, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix1") - 0.12, sfx.whoosh(0.45, False, 30), -6), (T["hood1"], sfx.thunk(31), -6), (T["stove1"], sfx.pop(32), -6),
               (T["fan1"], sfx.pop(33), -6), (T["fan1"] + 0.2, sfx.whirr(1.2, 120.0, 230.0, 34), -16), (T["pulls"], sfx.pop(35), -4),
               (T["fix1end"], sfx.ding(), -8), (T["fix1end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break2") - 0.12, sfx.whoosh(0.45, True, 40), -6), (T["grease"], sfx.pop(41), -6), (T["clog"], sfx.thunk(42), -6),
               (T["clog"] + 0.05, sfx.womp(), -10), (T["pipes"], sfx.pop(43), -6), (T["clog"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix2") - 0.12, sfx.whoosh(0.45, False, 45), -6), (T["mesh"], sfx.clank(520.0, 0.5, 46), -10), (T["catch"], sfx.pop(47), -6),
               (T["wash"], sfx.sizzle(0.8, 48), -14), (T["fix2end"], sfx.ding(), -8), (T["fix2end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break3") - 0.12, sfx.whoosh(0.45, True, 50), -6), (T["thru"], sfx.pop(51), -6), (T["dirty"], sfx.thunk(52), -6),
               (T["dirty"] + 0.05, sfx.womp(), -10), (T["dirty"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix3") - 0.12, sfx.whoosh(0.45, False, 54), -6), (T["duct"], sfx.pop(55), -6), (T["ceil"], sfx.thunk(56), -8),
               (T["house"], sfx.whoosh(0.6, True, 57), -8), (T["fix3end"], sfx.ding(), -8), (T["fix3end"] + 0.2, sfx.chime(), -6)]
        ev += [(s("break4") - 0.12, sfx.whoosh(0.45, True, 58), -6), (T["kitchens"], sfx.pop(59), -6), (T["noduct"], sfx.thunk(60), -4),
               (T["noduct"] + 0.05, sfx.womp(), -10), (T["noduct"] + 0.3, sfx.alarm(3, 820.0), -12)]
        ev += [(s("fix4") - 0.12, sfx.whoosh(0.45, False, 61), -6), (T["dl"], sfx.pop(62), -6), (T["char"], sfx.pop(63), -6),
               (T["back4"], sfx.whoosh(0.5, True, 64), -10), (T["washed"], sfx.buzz(0.3), -10), (T["repl"], sfx.pop(65), -4),
               (T["repl"] + 0.1, sfx.sparkle(0.7, 8, 66), -10), (T["fix4end"], sfx.ding(), -8), (T["fix4end"] + 0.2, sfx.chime(), -6)]
        ev += [(T["pause"], sfx.click(92), 0), (T["follow"] - 0.15, sfx.pop(93), -4), (T["ups"], sfx.beep(1100.0, 0.12), -8),
               (T["ups"] + 0.28, sfx.beep(1100.0, 0.12), -10)]
        ev += [(s("reveal") - 0.12, sfx.whoosh(0.45, True, 95), -6), (T["smoke5"], sfx.pop(96), -6), (T["dl5"], sfx.pop(97), -6),
               (T["cleans"], sfx.pop(98), -6), (T["back5"], sfx.pop(99), -4), (T["back5"] + 0.1, sfx.ding(), -8)]
        ev += [(s("stat") - 0.12, sfx.whoosh(0.45, False, 100), -6), (T["s1"], sfx.pop(198), -3), (T["s2"], sfx.pop(199), -3)]
        ev += [(s("stat") + 0.3 + 0.12 * i, sfx.tick(), -16) for i in range(6)]
        ev += [(T["cong2"], sfx.pop(101), -2), (T["cong2"], sfx.sparkle(1.4, 18, 102), -4), (e("closer") - 0.4, sfx.chime(), -6)]
        ev += [(s("tag") - 0.2, sfx.whoosh(0.45, False, 104), -6), (T["smoke6"], sfx.pop(105), -6), (T["bath6"], sfx.sizzle(0.6, 106), -12),
               (T["bath6"] + 0.2, sfx.pop(107), -6), (T["back6"], sfx.whoosh(0.5, True, 108), -8), (T["back6"] + 0.5, sfx.womp(), -10)]
        return ev


NAME = "rangehood"
EPISODE = RangeHood
