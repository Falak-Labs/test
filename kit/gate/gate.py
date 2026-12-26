#!/usr/bin/env python3
"""Quality gate for a finished Short, run BEFORE it is queued or uploaded.

    python3 -I gate.py VIDEO.mp4 --project build-it|dark|yallah --lang en|ar|ma|pa
                       [--kind why|whatif|fact|chat|rule|jinn|phrase|wheel] [--title "..."]
                       [--caption "..." | --caption-file F] [--script-file F]
                       [--min SECONDS] [--max SECONDS] [--no-log]

It prints one line per check (ok / WARN / FAIL), writes VIDEO.gate.jpg (8 frames with the phone
safe box drawn in yellow: LOOK at it), appends one row to learn/gate-log.tsv and ends with
"GATE: PASS" or "GATE: FAIL (...)" (exit code 0 or 1). A FAIL is never queued.

Needs ffmpeg and ffprobe. Pillow is used for the picture when it is installed.
The rules come from the growth lead's playbooks (/mnt/project-files/growth/playbook/).
"""
import argparse, hashlib, json, os, re, subprocess, sys, time

W, H = 1080, 1920
SAFE = (60, 220, 940, 1440)                 # x0, y0, x1, y1 on 1080x1920 (Ahmad's phone rule)
BANDS = {                                    # seconds (min, max) per project and kind
    ('build-it', 'why'): (28, 38), ('build-it', 'whatif'): (38, 50), ('build-it', 'fact'): (13, 30), ('build-it', None): (18, 50),
    ('dark', 'chat'): (26, 45), ('dark', 'rule'): (24, 40), ('dark', 'jinn'): (45, 75), ('dark', None): (24, 75),
    ('yallah', 'phrase'): (22, 40), ('yallah', 'wheel'): (28, 45), ('yallah', None): (22, 45),
}
WORDS_A_SECOND = {'en': 3.3, 'ar': 2.3}      # Build-It voices at the engine's pace 1.12 (Timothy, Mansour): words spoken per second
MOVE = {'build-it': 3.0, 'dark': 0.8, 'yallah': 1.5}   # least change between the stills at 0.1, 1.0 and 2.0 s (a chat adds one bubble, a drawn scene moves the whole picture)
LOG = os.environ.get('GATE_LOG') or '/mnt/project-files/growth/learn/gate-log.tsv'   # skipped when that folder is not there
AR = re.compile(r'[\u0621-\u064A]')
TASHKEEL = re.compile(r'[\u064B-\u0652\u0670]')


def run(cmd, binary=False):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return (p.stdout if binary else p.stdout.decode('utf-8', 'replace')), p.stderr.decode('utf-8', 'replace')


def probe(path):
    out, _ = run(['ffprobe', '-v', 'error', '-print_format', 'json', '-show_streams', '-show_format', path])
    j = json.loads(out or '{}')
    v = next((s for s in j.get('streams', []) if s.get('codec_type') == 'video'), None)
    a = next((s for s in j.get('streams', []) if s.get('codec_type') == 'audio'), None)
    dur = float(j.get('format', {}).get('duration') or 0)
    fps = 0.0
    if v:
        n, _, d = (v.get('avg_frame_rate') or '0/1').partition('/')
        fps = float(n) / float(d or 1) if float(d or 1) else 0.0
    return v, a, dur, fps


def label_check(path):
    """Build-It: the engine (kit/decoded/decoded.py) measures every label of a render on the finished picture and
    writes the result into the file itself (mp4 comment "labels=OK" or "labels=FAIL:<n>") and, with the details, next
    to its render as <video>.safe.txt. Returns (verdict or None, detail lines)."""
    out, _ = run(['ffprobe', '-v', 'error', '-show_entries', 'format_tags=comment', '-of', 'default=nw=1:nk=1', path])
    m = re.search(r'labels=(OK|FAIL)', out)
    rows = []
    if os.path.isfile(path + '.safe.txt'):
        rows = [x.strip() for x in open(path + '.safe.txt', encoding='utf-8') if x.strip() and x.strip() != 'OK']
    return (m.group(1) if m else None), rows


def place_check(path):
    """Build-It: the engine also notes in the mp4 comment whether the build drew its own background ("bg=own") or stands
    in the workshop ("bg=workshop"). Returns 'own', 'workshop' or None (a file rendered before Dec 26 2026)."""
    out, _ = run(['ffprobe', '-v', 'error', '-show_entries', 'format_tags=comment', '-of', 'default=nw=1:nk=1', path])
    m = re.search(r'bg=(own|workshop)', out)
    return m.group(1) if m else None


def gray(path, t, w=90, h=160):
    """One frame at time t as w*h grey bytes (fast seek)."""
    out, _ = run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, t):.3f}', '-i', path, '-frames:v', '1',
                  '-vf', f'scale={w}:{h},format=gray', '-f', 'rawvideo', '-'], binary=True)
    return out if len(out) == w * h else None


def diff(a, b):
    if not a or not b: return 0.0
    return sum(abs(x - y) for x, y in zip(a, b)) / len(a)


def stats(a):
    m = sum(a) / len(a)
    return m, (sum((x - m) ** 2 for x in a) / len(a)) ** 0.5


def loudness(path):
    _, err = run(['ffmpeg', '-v', 'info', '-i', path, '-vn', '-af', 'loudnorm=print_format=json', '-f', 'null', '-'])
    m = re.search(r'\{[^{}]*"input_i"[^{}]*\}', err, re.S)
    if not m: return None, None
    j = json.loads(m.group(0))
    return float(j['input_i']), float(j['input_tp'])


def silences(path):
    _, err = run(['ffmpeg', '-v', 'info', '-i', path, '-vn', '-af', 'silencedetect=noise=-45dB:d=1.5', '-f', 'null', '-'])
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', err)]
    du = [float(x) for x in re.findall(r'silence_duration: ([\d.]+)', err)]
    return list(zip(st, du))


def sheet(path, times, out):
    try:
        from PIL import Image, ImageDraw
    except Exception:
        return False
    tw, th = 270, 480
    img = Image.new('RGB', (tw * 4, th * 2), (20, 20, 20))
    d = ImageDraw.Draw(img)
    for k, t in enumerate(times):
        raw, _ = run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, t):.3f}', '-i', path, '-frames:v', '1',
                      '-vf', f'scale={tw}:{th}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], binary=True)
        if len(raw) != tw * th * 3: continue
        fr = Image.frombytes('RGB', (tw, th), raw)
        x0, y0 = (k % 4) * tw, (k // 4) * th
        img.paste(fr, (x0, y0))
        s = tw / W
        d.rectangle([x0 + SAFE[0] * s, y0 + SAFE[1] * s, x0 + SAFE[2] * s, y0 + SAFE[3] * s], outline=(255, 220, 0), width=2)
        d.rectangle([x0, y0, x0 + 78, y0 + 18], fill=(0, 0, 0))
        d.text((x0 + 4, y0 + 3), f'{t:5.1f} s', fill=(255, 255, 255))
    img.save(out, quality=82)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video')
    ap.add_argument('--project', required=True, choices=['build-it', 'dark', 'yallah'])
    ap.add_argument('--lang', required=True, choices=['en', 'ar', 'ma', 'pa'])
    ap.add_argument('--kind')
    ap.add_argument('--title'); ap.add_argument('--caption'); ap.add_argument('--caption-file'); ap.add_argument('--script-file')
    ap.add_argument('--min', type=float); ap.add_argument('--max', type=float)
    ap.add_argument('--no-log', action='store_true')
    a = ap.parse_args()
    fails, warns = [], []

    def ok(msg): print('ok    ' + msg)
    def warn(msg): warns.append(msg); print('WARN  ' + msg)
    def fail(msg): fails.append(msg); print('FAIL  ' + msg)

    if not os.path.isfile(a.video):
        print('FAIL  no such file'); print('GATE: FAIL (1): no such file'); return 1
    v, au, dur, fps = probe(a.video)

    # 1. container
    if not v: fail('no video stream')
    else:
        w, h = int(v.get('width', 0)), int(v.get('height', 0))
        (ok if (w, h) == (W, H) else fail)(f'size {w}x{h} (must be {W}x{H})')
        (ok if fps >= 23.9 else fail)(f'{fps:.1f} frames a second (24 or more)')
    if not au: fail('no sound stream')
    lo, hi = BANDS.get((a.project, a.kind), BANDS[(a.project, None)])
    lo = a.min if a.min is not None else lo; hi = a.max if a.max is not None else hi
    (ok if lo <= dur <= hi else fail)(f'length {dur:.1f} s (allowed {lo:g}-{hi:g} s for {a.project} {a.kind or "any"})')
    if a.project == 'build-it' and dur and not lo <= dur <= hi:
        wps = WORDS_A_SECOND['ar' if a.lang == 'ar' else 'en']      # measured on 26 builds at the engine's pace of 1.12
        if dur < lo: print(f'      too short: add about {int((lo + 2 - dur) * wps) + 1} words to the script (one more step or number) and voice it again.')
        else: print(f'      too long: cut about {int((dur - hi + 2) * wps) + 1} words from the script and voice it again.')
        print("      Never change the voice pace to reach a length: VOICE_SPEED stays 1.12 (Ahmad's rule), the engine ignores a slower one.")

    # 2. sound
    lufs = tp = None
    if au:
        lufs, tp = loudness(a.video)
        if lufs is None: warn('could not measure loudness')
        else:
            (ok if -17.0 <= lufs <= -12.0 else fail)(f'loudness {lufs:.1f} LUFS (allowed -17 to -12, target -14)')
            if tp is not None and tp > -0.3: warn(f'true peak {tp:.1f} dB (keep under -0.5)')
        sil = silences(a.video)
        early = [s for s in sil if s[0] < 1.0]
        long_ = [s for s in sil if s[1] >= 2.5 and s[0] < dur - 1.0]
        if early: fail(f'silent start: {early[0][1]:.1f} s without sound (the voice starts at 0.0 s)')
        elif long_: fail(f'{long_[0][1]:.1f} s of silence at {long_[0][0]:.1f} s')
        else: ok('no silent start, no silent gap')

    # 3. picture: first frames, motion, static ending
    m01 = m12 = tail = 0.0
    if v and dur > 4:
        f0, f1, f2 = gray(a.video, 0.1), gray(a.video, 1.0), gray(a.video, 2.0)
        if f0:
            mean, sd = stats(f0)
            (ok if (sd >= 10 and 15 <= mean <= 245) else fail)(f'first frame is a real picture (brightness {mean:.0f}, contrast {sd:.0f})')
        m01, m12 = diff(f0, f1), diff(f1, f2)
        mv = MOVE.get(a.project, 3.0)
        (ok if (m01 >= mv and m12 >= mv) else fail)(f'first 2 seconds move (change {m01:.1f} and {m12:.1f}, {mv:g} or more each): no static title card')
        prev = None; run_ = 0.0; t = dur - 0.25
        while t > max(0, dur - 8):
            g = gray(a.video, t)
            if prev is not None and diff(g, prev) >= 1.2: break
            if prev is not None: run_ += 0.5
            prev = g; t -= 0.5
        tail = run_
        if tail > 3.5: fail(f'static ending card of about {tail:.1f} s (2 s at most: viewers swipe away and it becomes the thumbnail)')
        elif tail > 2.0: warn(f'ending stands still about {tail:.1f} s (aim for under 2 s)')
        else: ok(f'ending keeps moving (still part about {tail:.1f} s)')
        times = [0.1, 1.0, 2.0, dur * 0.25, dur * 0.5, dur * 0.75, max(0, dur - 2.5), max(0, dur - 0.4)]
        out = a.video + '.gate.jpg'
        if sheet(a.video, times, out): print(f'LOOK  {out}  (yellow box = phone safe area; all text must be inside it)')
        if a.project == 'build-it':
            verdict, rows = label_check(a.video)
            if verdict == 'FAIL' or rows:
                for r in rows[:6]: print('      ' + r)
                fail('a label leaves the phone safe area (x 60-940, y 220-1440): put it above the captions with slabel() or move it, and render again')
            elif verdict == 'OK': ok('every label stays inside the phone safe area (measured by the engine on every frame)')
            else: warn('no label check in this file (not rendered by the current kit/decoded/decoded.py): judge the labels on the picture')
            if a.kind == 'whatif':
                place = place_check(a.video)
                if place == 'workshop':
                    fail('this "What if" stands in the workshop: its build has no make_bg(kind) of its own. Do this: copy make_bg '
                         'and MATS from kit/decoded/builds/tap/tap.py into the build, draw the PLACE of the question there (no bench, '
                         'no pegboard, no workshop window in any scene), make the thing big in frame 1, and render again '
                         '(playbook/build-it.md, rule "WHAT IF OPENS IN ITS OWN PLACE"). Do not send the video as it is')
                elif place == 'own': ok('a "What if" in its own place (the build draws its own background)')
                else: warn('no place note in this file (rendered before Dec 26 2026): check on the picture that no scene stands in the workshop')
        else: warn('Pillow missing: no picture written, check stills by hand')

    # 4. title
    if a.title is not None:
        t = a.title.strip()
        if not t: fail('title is empty')
        else:
            if re.match(r'^(ep|sm)?\d+[\s_-]', t, re.I) or (' ' not in t) or re.search(r'[-_ ](en|ar|ma|pa)$', t, re.I):
                fail(f'title looks like a file name: "{t}"')
            if len(t) > 100: fail(f'title has {len(t)} characters (YouTube allows 100)')
            elif len(t) > 70: warn(f'title has {len(t)} characters (over 70 gets cut on phones)')
            if a.lang in ('ar', 'ma', 'pa') and not AR.search(t): fail('title has no Arabic for an Arabic account')
            if a.kind in ('why', 'whatif', 'fact', 'rule', 'phrase', 'jinn') and not re.search(r'#\s?\d+', t): warn('numbered series title without "#N"')
            if a.project == 'dark' and re.search(r'قصة خيالية|fiction', t, re.I): fail('fiction label in the title (Ahmad: no label)')
            if not [f for f in fails if 'title' in f]: ok(f'title: {t}')

    # 5. caption
    cap = a.caption
    if a.caption_file and os.path.isfile(a.caption_file): cap = open(a.caption_file, encoding='utf-8').read()
    if cap is not None:
        tags = re.findall(r'#[^\s#\d][^\s#]*', cap)
        (ok if len(tags) <= 5 else fail)(f'{len(tags)} hashtags in the caption (5 at most)')
        if not cap.strip(): fail('caption is empty')

    # 6. voice script
    if a.script_file and os.path.isfile(a.script_file):
        s = open(a.script_file, encoding='utf-8').read()
        words = len(s.split())
        if a.lang in ('ar', 'ma', 'pa'):
            letters = len(AR.findall(s)); marks = len(TASHKEEL.findall(s))
            ratio = marks / letters if letters else 0
            if letters and marks == 0: fail('Arabic script has no tashkeel at all (Ahmad: add it on words that can be misread)')
            elif letters and ratio < 0.02: warn(f'very little tashkeel ({marks} marks on {letters} letters)')
            else: ok(f'tashkeel present ({marks} marks), {words} words')
        else:
            ok(f'{words} words')
        if dur: print(f'      pace {words / dur:.2f} words a second')

    # 7. log + duplicate
    sha = hashlib.sha1(open(a.video, 'rb').read()).hexdigest()[:16]
    name = os.path.basename(a.video)
    try:
        if os.path.isfile(LOG):
            for line in open(LOG, encoding='utf-8'):
                c = line.rstrip('\n').split('\t')
                if len(c) > 5 and c[5] == sha and c[4] != name: warn(f'the same file was already checked as {c[4]} ({c[0]})'); break
        if not a.no_log and os.path.isdir(os.path.dirname(os.path.dirname(LOG))):
            os.makedirs(os.path.dirname(LOG), exist_ok=True)
            new = not os.path.isfile(LOG)
            with open(LOG, 'a', encoding='utf-8') as f:
                if new: f.write('time_utc\tproject\tlang\tkind\tfile\tsha1\tseconds\tlufs\tmove_0_1\tmove_1_2\tstill_end\tverdict\treasons\n')
                f.write('\t'.join([time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), a.project, a.lang, a.kind or '', name, sha,
                                   f'{dur:.1f}', '' if lufs is None else f'{lufs:.1f}', f'{m01:.1f}', f'{m12:.1f}', f'{tail:.1f}',
                                   'FAIL' if fails else 'PASS', '; '.join(fails + ['warn: ' + w for w in warns])]) + '\n')
    except Exception as e:
        print(f'      (log not written: {e})')

    if fails:
        print(f'GATE: FAIL ({len(fails)}): ' + '; '.join(fails)); return 1
    print('GATE: PASS' + (f' with {len(warns)} warning(s)' if warns else '')); return 0


if __name__ == '__main__':
    sys.exit(main())
