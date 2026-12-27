#!/usr/bin/env python3
"""Word timings for a long voice without a transcription:  python3 align.py <slug> <en|ar> part1.mp3 part2.mp3 ...
The text is read from videos/<slug>.text.json ({"en": ["part 1 text", ...]}). Sentence ends are matched to the pauses in the audio
and words share the time between two pauses by length. Writes <lang> into videos/<slug>.words.json and $OUT/<slug>-<lang>-voice.wav."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', '/tmp/funny3d'); os.makedirs(OUT, exist_ok=True)

def pauses(mp3):
    r = subprocess.run(['ffmpeg','-i',mp3,'-af','silencedetect=n=-32dB:d=0.14','-f','null','-'], capture_output=True, text=True).stderr
    dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp3], capture_output=True, text=True).stdout)
    s = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]; e = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    return [(a,b) for a,b in zip(s,e) if a > .05 and b < dur-.05], dur

def weight(w): return len(re.sub(r'[^\w]|[\u064b-\u0652]', '', w)) + 1.6

def align(text, mp3):
    words = [w for w in text.split() if not w.startswith('[')]
    gaps, dur = pauses(mp3)
    total = sum(map(weight, words)); cum = [0]
    for w in words: cum.append(cum[-1] + weight(w))
    ends = [i+1 for i,w in enumerate(words[:-1]) if w[-1] in '.?!:,،؟']      # places where the voice may breathe
    # choose, in order, the pause for each breathing place: dynamic programme on predicted time and pause length
    G = len(gaps); INF = 1e9
    best = {(-1,-1): (0, [])}                                               # (place, gap) -> (cost, matches)
    for pi,p in enumerate(ends):
        strong = words[p-1][-1] in '.?!؟'
        new = dict(best)
        for (qi,g),(c,m) in best.items():
            for h in range(g+1, G):
                a,b = gaps[h]
                t0 = gaps[g][1] if g >= 0 else 0; w0 = cum[ends[qi]] if qi >= 0 else 0
                want = (cum[p]-w0)/total*dur; got = a-t0
                if got > want*2.5+1.5: break
                cost = c + abs(got-want) - (b-a)*(4 if strong else 2) - .35
                if (pi,h) not in new or cost < new[(pi,h)][0]: new[(pi,h)] = (cost, m+[(p,h)])
        best = new
    tail = lambda kv: kv[1][0] + abs((dur - (gaps[kv[0][1]][1] if kv[0][1] >= 0 else 0)) - (total - (cum[ends[kv[0][0]]] if kv[0][0] >= 0 else 0))/total*dur)
    matches = min(best.items(), key=tail)[1][1]
    anchors = [(0, 0.0)] + [(p, gaps[h]) for p,h in matches] + [(len(words), dur)]
    out = []
    for (i,a),(j,b) in zip(anchors, anchors[1:]):
        t0 = a[1] if isinstance(a, tuple) else a; t1 = b[0] if isinstance(b, tuple) else b
        span = cum[j]-cum[i]
        for k in range(i,j): out.append([words[k], round(t0+(cum[k]-cum[i])/span*(t1-t0),3), round(t0+(cum[k+1]-cum[i])/span*(t1-t0),3)])
    return out, dur

if __name__ == '__main__':
    slug, lang, parts = sys.argv[1], sys.argv[2], sys.argv[3:]
    text = json.load(open(f'{HERE}/videos/{slug}.text.json'))[lang]
    assert len(text) == len(parts), f'{len(text)} text parts, {len(parts)} audio parts'
    words, t0, wavs = [], 0.0, []
    for i,(tx,mp3) in enumerate(zip(text,parts)):
        w, _ = align(tx, mp3); words += [[x, round(a+t0,3), round(b+t0,3)] for x,a,b in w]
        wav = f'{OUT}/{slug}-{lang}-v{i}.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',mp3,'-ac','1','-ar','48000',wav], check=True); wavs.append(wav)
        t0 += float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav], capture_output=True, text=True).stdout)
    lst = f'{OUT}/{slug}-{lang}-v.txt'; open(lst,'w').write(''.join(f"file '{w}'\n" for w in wavs))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c','copy',f'{OUT}/{slug}-{lang}-voice.wav'], check=True)
    p = f'{HERE}/videos/{slug}.words.json'; d = json.load(open(p)) if os.path.exists(p) else {}
    d[lang] = words; json.dump(d, open(p,'w'), ensure_ascii=False)
    print(f'{lang}: {len(words)} words, {t0:.1f} s of voice, {t0/1.12:.1f} s in the video')
