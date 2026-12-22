# Dark Told Me long-video compiler: python3 long.py spec.json  (spec: slug, lang, title, sub, follow, parts[[cdn, label]])
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
S = json.load(open(sys.argv[1])); W, H = 1080, 1920; CDN = 'https://d2ol7oe51mr4n9.cloudfront.net/user_3JVoPmIx9s2blaONPVU7QOaTPpM/'
AR = S['lang'] == 'ar'; F = '/home/user/draw/fonts/' + ('Tajawal-Black.ttf' if AR else 'Poppins-Black.ttf')
FB = '/home/user/draw/fonts/' + ('Tajawal-Bold.ttf' if AR else 'Poppins-Bold.ttf')
D = os.path.abspath(S['slug']); os.makedirs(D, exist_ok=True); os.chdir(D)
def run(c): subprocess.run(c, shell=True, check=True)
def font(p, s): return ImageFont.truetype(p, s, layout_engine=ImageFont.Layout.RAQM)
def wrap(d, t, f, w):
    out, line = [], ''
    for word in t.split():
        x = (line + ' ' + word).strip()
        if d.textlength(x, font=f, direction='rtl' if AR else None) > w and line: out.append(line); line = word
        else: line = x
    return out + [line]
def card(path, big, lines, accent=(200, 30, 30), small=None):
    im = Image.new('RGB', (W, H), (8, 8, 10)); d = ImageDraw.Draw(im)
    for y in range(H):  # red vignette glow
        v = int(30 * max(0, 1 - abs(y - H / 2) / (H / 2))); d.line([(0, y), (W, y)], fill=(8 + v, 6, 8))
    fb = font(F, 230); d.text((W / 2, 620), big, font=fb, fill=accent, anchor='mm')
    f = font(F, 74); y = 860
    for l in [x for t in lines for x in wrap(d, t, f, 920)]:
        d.text((W / 2, y), l, font=f, fill='white', anchor='mm', direction='rtl' if AR else None); y += 100
    if small:
        fs = font(FB, 52); tw = d.textlength(small, font=fs, direction='rtl' if AR else None); hw = max(400, tw / 2 + 60); d.rounded_rectangle([W / 2 - hw, 1500, W / 2 + hw, 1600], 40, fill=(255, 205, 0))
        d.text((W / 2, 1550), small, font=fs, fill='black', anchor='mm', direction='rtl' if AR else None)
    im.save(path)
ENC = '-c:v libx264 -preset veryfast -crf 23 -maxrate 3M -bufsize 6M -pix_fmt yuv420p -r 30 -c:a aac -ar 44100 -ac 2 -b:a 128k'
def still(png, sec, out):
    run(f'ffmpeg -loglevel error -y -loop 1 -t {sec} -i {png} -f lavfi -t {sec} -i "sine=f=55:r=44100,volume=0.08" -vf "fade=in:0:8,fade=out:st={sec-0.3}:d=0.3" -shortest {ENC} {out}')
n = len(S['parts']); lst = []
card('intro.png', S['num'], [S['title'], S['sub']], small=S['follow']); still('intro.png', 4, 'p00.mp4'); lst.append('p00.mp4')
for i, (cdn, label) in enumerate(S['parts'], 1):
    if os.path.exists(f'e{i}.mp4'): lst += [f'c{i}.mp4', f'e{i}.mp4']; continue  # part already encoded (re-run after a card fix)
    run(f'curl -sf -o src{i}.mp4 {CDN}{cdn}')
    card(f'c{i}.png', f'#{i}', [label]); still(f'c{i}.png', 2, f'c{i}.mp4'); lst.append(f'c{i}.mp4')
    run(f'ffmpeg -loglevel error -y -i src{i}.mp4 -vf "scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30" -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100" {ENC} e{i}.mp4'); lst.append(f'e{i}.mp4')
card('end.png', '👁' if False else S['num'], [S['endline']], small=S['follow']); still('end.png', 5, 'pz.mp4'); lst.append('pz.mp4')
open('list.txt', 'w').write(''.join(f"file '{x}'\n" for x in lst))
run(f'ffmpeg -loglevel error -y -f concat -safe 0 -i list.txt -c copy -movflags +faststart {S["slug"]}.mp4')
# chapter times for the description
t, ch = 0.0, []
def dur(f): return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {f}', shell=True))
t += dur('p00.mp4')
for i, (cdn, label) in enumerate(S['parts'], 1):
    ch.append(f'{int(t//60)}:{int(t%60):02d} #{i} {label}'); t += dur(f'c{i}.mp4') + dur(f'e{i}.mp4')
ch[0] = '0:00' + ch[0][ch[0].index(' '):]
json.dump({'chapters': ch, 'total': dur(f'{S["slug"]}.mp4')}, open('meta.json', 'w'), ensure_ascii=False)
print('OK', S['slug'], round(dur(f'{S["slug"]}.mp4')), os.path.getsize(f'{S["slug"]}.mp4'))
