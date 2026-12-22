"""Make the page folder of one v2 Short: the page, its fonts and the pictures this lesson uses.
usage: python3 mkpage.py <page_dir>      (script.js must already be there: it names the cast, the scene and the icon)
Pictures: yallah/v2/art/<sprite>/{base,talk1,talk2,blink}.png (a character), yallah/v2/art/bg/<name>.jpg (a scene).
A character without its two mouths and its blink stops the build, unless YS_PLAIN_OK=1 (tests with stand-in art)."""
import json, os, shutil, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.environ.get("YS_ART") or os.path.join(HERE, "art")
page = sys.argv[1]
S = json.loads(open(f"{page}/script.js", encoding="utf-8").read()[len("window.SCRIPT="):].rstrip().rstrip(";"))
for f in ("index.html", "main.js"):
    shutil.copy(os.path.join(HERE, "page", f), f"{page}/{f}")
shutil.copytree(os.path.join(HERE, "page", "fonts"), f"{page}/fonts", dirs_exist_ok=True)
os.makedirs(f"{page}/art", exist_ok=True)
plain = []
for key, c in S["cast"].items():
    for part in ("base", "talk1", "talk2", "blink"):
        src = os.path.join(ART, c["sprite"], part + ".png")
        if os.path.exists(src):
            shutil.copy(src, f"{page}/art/{key}_{part}.png")
        elif part == "base":
            sys.exit(f"the picture of {c['sprite']} is missing: {src}")
        else:
            plain.append(f"{c['sprite']}/{part}")
if plain and not os.environ.get("YS_PLAIN_OK"):      # a face that cannot move must never reach a published Short
    sys.exit("mouths or blink are missing: " + ", ".join(plain) + " (make them in the art lab, or set YS_PLAIN_OK=1 for a test)")
bg = os.path.join(ART, "bg", S["bg"] + ".jpg")
if not os.path.exists(bg):
    sys.exit(f"the scene {S['bg']} is missing: {bg}")
shutil.copy(bg, f"{page}/art/bg.jpg")
Image.open(os.path.join(HERE, "..", "kit", "brand", f"yallahsay-{S['theme']}.png")).convert("RGB").resize((400, 400), Image.LANCZOS).save(f"{page}/art/logo.png")
if S.get("icon"):
    src = os.path.join(HERE, "..", "kit", "stickers", S["icon"] + ".png")
    if not os.path.exists(src):
        sys.exit(f"sticker {S['icon']} is not in the kit: add it with kit/tools/sticker.py")
    shutil.copy(src, f"{page}/art/icon.png")
print("page", page, "cast", " ".join(c["sprite"] for c in S["cast"].values()), "scene", S["bg"])
