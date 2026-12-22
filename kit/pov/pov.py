#!/usr/bin/env python3
"""Build-It "POV: you're a ___" renderer (style approved by Ahmad on Dec 15 2026; kit/pov/README.md).
  python3 pov.py words AUDIO.mp3 en|ar        -> AUDIO.words.json (faster-whisper word times), only when the voice
                                                 came without word times (ElevenLabs' MCP returns them: use those)
  python3 pov.py render spec.json             -> spec["out"] (1080x1920, 30 fps, -14 LUFS, <= 8 Mb/s)
spec.json: {"lang":"en"|"ar","audio":"v.mp3","words":"v.words.json" ([[word,start,end],...]),
  "imgs":["b1.png",...,"b6.png"], "cuts":[[img_index,start,end,z0,z1,shake],...] (seconds, together 0..total),
  "steps":[[start,end,"STEP 1 · THE TAG"],...], "hi":["SUITCASE",...] (caption chunks with these words are yellow),
  "end":["TOMORROW:","POV: YOU'RE A LETTER"], "total":30.0, "out":"out.mp4", "offset":0.3 (voice starts here)}
Every text (English and Arabic) is drawn by PIL with RAQM (libass breaks Arabic) and overlaid. Fonts: ./fonts next
to this file (Montserrat-ExtraBold.ttf, Tajawal-ExtraBold.ttf)."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))


def run(c):
    subprocess.run(c, shell=True, check=True)


def font(lang, size):
    f = "Tajawal-ExtraBold.ttf" if lang == "ar" else "Montserrat-ExtraBold.ttf"
    return ImageFont.truetype(os.path.join(HERE, "fonts", f), size, layout_engine=ImageFont.Layout.RAQM)


def text_png(lines, out, lang, size, color, y_frac):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = font(lang, size)
    kw = dict(direction="rtl", language="ar") if lang == "ar" else {}
    lh = int(size * 1.25)
    y = int(1920 * y_frac) - lh * len(lines) // 2
    for ln in lines:
        w = d.textlength(ln, font=f, **kw)
        f2 = f
        if w > 1000:  # shrink a long line to fit
            f2 = font(lang, int(size * 1000 / w))
            w = d.textlength(ln, font=f2, **kw)
        d.text(((1080 - w) / 2, y), ln, font=f2, fill=color, stroke_width=max(4, size // 13), stroke_fill=(0, 0, 0, 255), **kw)
        y += lh
    im.save(out)


def words_cmd(audio, lang):
    from faster_whisper import WhisperModel
    m = WhisperModel("small" if lang == "en" else "medium", device="cpu", compute_type="int8", cpu_threads=4)
    segs, _ = m.transcribe(audio, language=lang, word_timestamps=True, beam_size=3)
    w = [[x.word.strip(), round(x.start, 2), round(x.end, 2)] for s in segs for x in s.words]
    out = os.path.splitext(audio)[0] + ".words.json"
    json.dump(w, open(out, "w"), ensure_ascii=False)
    print(out, len(w), "words, ends", w[-1][2])
    for i, x in enumerate(w):
        print(i, x[1], x[0])


def chunks(words, maxw):
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or w[0][-1:] in ".?!,،؟…":
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def render(spec_path):
    S = json.load(open(spec_path))
    os.chdir(os.path.dirname(os.path.abspath(spec_path)))
    L = S["lang"]
    T = float(S["total"])
    off = S.get("offset", 0.3)
    tmp = "_t"
    os.makedirs(tmp, exist_ok=True)
    parts = []
    for i, (ix, a, b, z0, z1, sh) in enumerate(S["cuts"]):
        n = int(round((b - a) * FPS))
        p = f"{tmp}/c{i}.mp4"
        vf = (f"scale=1520:2688,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
              f":d={n}:s=1080x1920:fps={FPS}")
        if sh:
            vf += f",pad=1180:2020:50:50,crop=1080:1920:50+{sh}*sin(t*37):50+{sh}*cos(t*29)"
        run(f"ffmpeg -y -v error -loop 1 -i {S['imgs'][ix]} -t {b-a} -vf \"{vf},format=yuv420p\" -r {FPS} "
            f"-c:v libx264 -preset veryfast -crf 20 {p}")
        parts.append(p)
    open(f"{tmp}/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
    run(f"ffmpeg -y -v error -f concat -safe 0 -i {tmp}/list.txt -c copy {tmp}/v.mp4")
    W = json.load(open(S["words"]))
    hi = [h.upper() for h in S.get("hi", [])]
    ov = []  # (png, start, end)
    cs = chunks(W, 3)
    for i, c in enumerate(cs):
        a = c[0][1] + off
        b = (cs[i + 1][0][1] + off) if i + 1 < len(cs) else c[-1][2] + off + 0.3
        t = " ".join(x[0] for x in c)
        t = t.upper() if L == "en" else t
        yel = any(h in t.upper() for h in hi)
        p = f"{tmp}/w{i}.png"
        text_png([t], p, L, 92 if L == "en" else 90, (255, 229, 0, 255) if yel else (255, 255, 255, 255), 0.70)
        ov.append((p, a, min(b, T)))
    for i, (a, b, lab) in enumerate(S.get("steps", [])):
        p = f"{tmp}/s{i}.png"
        text_png([lab], p, L, 64, (255, 255, 255, 255), 0.11)
        ov.append((p, a, b))
    if S.get("end"):
        p = f"{tmp}/end.png"
        text_png(S["end"], p, L, 80, (255, 255, 255, 255), 0.5)
        ov.append((p, T - 1.7, T))
    ins = " ".join(f"-i {p}" for p, _, _ in ov)
    fc, last = "", "0:v"
    for k, (p, a, b) in enumerate(ov):
        fc += f"[{last}][{k+1}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{k}];"
        last = f"o{k}"
    run(f"ffmpeg -y -v error -i {tmp}/v.mp4 {ins} -filter_complex \"{fc.rstrip(';')}\" -map \"[{last}]\" -c:v libx264 "
        f"-preset veryfast -crf 21 -maxrate 8M -bufsize 16M -pix_fmt yuv420p {tmp}/vt.mp4")
    # audio: brown-noise room bed + voice (from offset) + a whoosh on every cut but the first
    cuts = [c[1] for c in S["cuts"][1:]]
    n = len(cuts)
    dl = int(off * 1000)
    wh = "".join(f"[w{i}]adelay={int((t-0.25)*1000)}|{int((t-0.25)*1000)}[x{i}];" for i, t in enumerate(cuts))
    fca = (f"[0]lowpass=f=300,volume=0.8[r];[1]adelay={dl}|{dl}[v];[2]highpass=f=800,afade=t=in:d=0.2,"
           f"afade=t=out:st=0.2:d=0.3,volume=0.25,asplit={n}" + "".join(f"[w{i}]" for i in range(n)) + ";" + wh
           + "[r][v]" + "".join(f"[x{i}]" for i in range(n)) + f"amix=inputs={n+2}:normalize=0,loudnorm=I=-14:TP=-1.5")
    run(f"ffmpeg -y -v error -f lavfi -i \"anoisesrc=c=brown:a=0.06:d={T}\" -i {S['audio']} -f lavfi "
        f"-i \"anoisesrc=c=pink:a=0.5:d=0.5\" -filter_complex \"{fca}\" -t {T} -ar 44100 {tmp}/a.m4a")
    run(f"ffmpeg -y -v error -i {tmp}/vt.mp4 -i {tmp}/a.m4a -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t {T} "
        f"-movflags +faststart {S['out']}")
    r = subprocess.run(f"ffprobe -v error -show_entries format=duration,size -of csv=p=0 {S['out']}", shell=True,
                       capture_output=True, text=True)
    print("OK", S["out"], r.stdout.strip())


if __name__ == "__main__":
    if sys.argv[1] == "words":
        words_cmd(sys.argv[2], sys.argv[3])
    else:
        render(sys.argv[2])
