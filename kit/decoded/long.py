# One ~5 min "decoded" long video (Ahmad, Dec 19 2026: "everyday ... 3 short more then 1 min ... and one long 5 mins").
# Joins 4-5 stories rendered with `decoded.py <build> <lang> --story`, with a drawn intro card (3.5 s), a numbered chapter
# card before each story (1.6 s) and a follow card at the end (5 s), all in the same cartoon workshop look.
#   python3 long.py en "How 5 everyday things are really made" out.mp4 a-en-story.mp4 "Bubble wrap" b-en-story.mp4 "Zippers" ...
import sys, os, subprocess
sys.argv = [sys.argv[0], 'builds/bubblewrap/bubblewrap.py', sys.argv[1]] + sys.argv[2:]   # borrow the engine's drawing
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
LANG_, TITLE, OUTF = sys.argv[2], sys.argv[3], sys.argv[4]
PAIRS = list(zip(sys.argv[5::2], sys.argv[6::2]))
sys.argv = sys.argv[:3]
exec(compile(open(os.path.join(HERE, 'decoded.py')).read().split("if __name__ == '__main__':")[0], 'decoded.py', 'exec'))

TMP = '/home/user/draw/long-tmp'; os.makedirs(TMP, exist_ok=True)

def card(path, dur, draw, sounds):
    a = Audio(dur + 0.3)
    for tp, snd in sounds: a.put(tp, snd)
    wav = path + '.wav'; a.save(wav)
    pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-ar', '44100', '-ac', '2',
        '-shortest', path], stdin=subprocess.PIPE)
    for fi in range(int(dur * FPS)):
        u = fi / FPS
        img = make_bg(MATS[draw[1]]) if fi == 0 else img0
        if fi == 0: img0 = img
        im = img.copy(); t = T(im); draw[0](t, u)
        im = im.convert('RGB').reduce(S)
        z = 1.16 + 0.05 * u / dur
        cw, ch_ = W / z, H / z
        im = im.resize((W, H), Image.BILINEAR, box=(470 - cw / 2, 1010 - ch_ / 2, 470 + cw / 2, 1010 + ch_ / 2))
        pr.stdin.write(im.tobytes())
    pr.stdin.close(); pr.wait(); os.remove(wav)

def wrap_lines(txt, size, maxw=760):
    f = F(BIG, size); d = ImageDraw.Draw(Image.new('RGB', (4, 4))); out = []; cur = ''
    for w in txt.split():
        c = (cur + ' ' + w).strip()
        if cur and d.textlength(c, font=f) > maxw: out.append(cur); cur = w
        else: cur = c
    return out + [cur]

def intro(t, u):
    lines = wrap_lines(TITLE, 92)
    for k, ln in enumerate(lines): label(t, 450, 760 + k * 115, ln, (u - 0.15 * k) / 0.7, (255, 214, 60), 92)
    for k in range(min(5, len(PAIRS))):
        t.ell(250 + k * 100, 1260 + 12 * math.sin(u * 4 + k), 36, 36, [(230, 80, 70), (60, 170, 180), (240, 200, 60), (80, 160, 90), (160, 90, 190)][k], 5)
def chapter(n, name):
    def f(t, u):
        label(t, 450, 900, f'#{n}', u / 0.4, (255, 255, 255), 230)
        for k, ln in enumerate(wrap_lines(name, 80)): label(t, 450, 1130 + k * 100, ln, (u - 0.2) / 0.5, (255, 214, 60), 80)
    return f
def outro(t, u):
    label(t, 450, 760, 'FOLLOW' if LANG == 'en' else 'تابعنا', u / 0.6, (255, 214, 60), 140)
    label(t, 450, 920, HANDLE, (u - 0.4) / 0.6, (255, 255, 255), 58)
    msg = 'New things decoded every day' if LANG == 'en' else 'كل يوم شي جديد ينكشف'
    label(t, 450, 1060, msg, (u - 0.8) / 0.6, (130, 230, 120), 54)

parts = []
p = f'{TMP}/intro.mp4'; card(p, 3.5, (intro, 0), [(0.0, whoosh(0.5, 0.2)), (0.4, ding(0.2))]); parts.append(p)
for n, (vid, name) in enumerate(PAIRS, 1):
    p = f'{TMP}/ch{n}.mp4'; card(p, 1.6, (chapter(n, name), n % 4), [(0.0, whoosh(0.4, 0.2)), (0.25, ding(0.15))]); parts.append(p)
    parts.append(vid)
p = f'{TMP}/outro.mp4'; card(p, 5.0, (outro, 0), [(0.0, whoosh(0.4, 0.2)), (0.5, ding(0.2))]); parts.append(p)

args = ['ffmpeg', '-v', 'error', '-y']
for p in parts: args += ['-i', p]
fc = ''.join(f'[{i}:v]fps=30,scale=1080:1920,setsar=1[v{i}];[{i}:a]aresample=44100,aformat=channel_layouts=stereo[a{i}];' for i in range(len(parts)))
fc += ''.join(f'[v{i}][a{i}]' for i in range(len(parts))) + f'concat=n={len(parts)}:v=1:a=1[v][a];[a]loudnorm=I=-14:TP=-1.5[an]'
args += ['-filter_complex', fc, '-map', '[v]', '-map', '[an]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-maxrate', '4M',
         '-bufsize', '8M', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-ar', '44100', '-movflags', '+faststart', OUTF]
subprocess.run(args, check=True)
print('done', OUTF)
