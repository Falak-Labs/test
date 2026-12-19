"""Code-drawn chat-story renderer (phone chat UI), used by the Dark Told Me and Yallah Say pilots.
Phone safe box (Dec 19 2026, Ahmad: "make sure the screen size"): every text, bubble and button sits inside
x 60-940, y 220-1440 (TikTok/Reels/Shorts cover the top 220 px, the right 140 px and the bottom 480 px).
Only plain background is drawn outside it."""
import math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 60, 940, 220, 1440
FD = '/home/user/draw/fonts/'
def font(name, size): return ImageFont.truetype(FD + name, size, layout_engine=ImageFont.Layout.RAQM)

def wrap(d, text, f, maxw):
    words = text.split(' '); lines = []; cur = ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def tone(f, length, amp, decay):
    n = int(length * SR); t = np.arange(n) / SR
    return amp * np.sin(2 * np.pi * f * t) * np.exp(-t * decay)

SND = {
    'buzz': lambda: (np.sign(np.sin(2 * np.pi * 110 * np.arange(int(0.35 * SR)) / SR)) * 0.25 * np.exp(-np.arange(int(0.35 * SR)) / SR * 4)),
    'ding': lambda: tone(1568, 0.5, 0.4, 6) + tone(2093, 0.5, 0.25, 7),
    'sent': lambda: tone(880, 0.12, 0.35, 30) + tone(1320, 0.12, 0.2, 35),
    'recv': lambda: np.concatenate([tone(988, 0.1, 0.35, 20), tone(1319, 0.25, 0.35, 12)]),
    'type': lambda: (np.random.default_rng(3).standard_normal(int(0.04 * SR)) * 0.08),
    'sting': lambda: (np.random.default_rng(7).standard_normal(int(1.4 * SR)) * 0.6 * np.exp(-np.arange(int(1.4 * SR)) / SR * 3)
                      + tone(55, 1.4, 0.7, 1.5) + tone(1760, 1.4, 0.25, 4)),
    'heart': lambda: np.concatenate([tone(60, 0.12, 0.8, 25), np.zeros(int(0.12 * SR)), tone(55, 0.14, 0.7, 25)]),
}

def render(out, title, status, msgs, theme, overlays, total, bed=None, voice=None, rtl=True, glitch_at=None, end_card=None):
    """msgs: list of dict(t, side 'me'|'them', text, sender(optional), typing(sec before)).
    overlays: list of (t0, t1, draw_fn(d, im, t)). bed: fn(n_samples)->array."""
    fT = font(theme['font'], 46); fN = font(theme['font_b'], 50); fS = font(theme['font'], 30); fM = font(theme['font'], theme.get('msize', 50))
    audio = np.zeros(int((total + 2) * SR))
    if bed is not None: audio[:] += bed(len(audio))
    def put(t, s):
        a = max(0, int(t * SR)); audio[a:a + len(s)] += s[:max(0, len(audio) - a)]
    for m in msgs:
        if m.get('typing') and m['side'] == 'them':
            tt = m['t'] - m['typing']
            while tt < m['t'] - 0.1:
                put(tt, SND['type']()); tt += 0.18
        if m['side'] != 'note': put(m['t'], SND['sent']() if m['side'] == 'me' else SND['recv']())
        if m.get('sound'): put(m['t'], SND[m['sound']]())
    for (t, s) in (theme.get('extra_sounds') or []): put(t, SND[s]())
    if voice is not None:
        for (t, arr) in voice: put(t, arr)
    pk = np.abs(audio).max()
    if pk > 0: audio = audio / pk * 0.9
    with wave.open(out + '.wav', 'wb') as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes((audio * 32767).astype(np.int16).tobytes())
    proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-i', out + '.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                             '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    tmp = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    maxw = 700
    # pre-layout bubbles
    lay = []
    for m in msgs:
        ff = m.get('font_obj', fM)
        if m.get('vn'):
            lay.append(([], 600, 140, 0)); continue
        lines = wrap(tmp, m['text'], ff, maxw)
        lh = ff.size + 14
        bw = max(tmp.textlength(l, font=ff) for l in lines) + 56
        bh = lh * len(lines) + 40 + (44 if m.get('sender') else 0)
        lay.append((lines, bw, bh, lh))
    top, bottom = 390, 1340   # chat area; header 220-370, composer 1350-1440
    nfr = int(total * FPS)
    for fi in range(nfr):
        t = fi / FPS
        im = Image.new('RGB', (W, H), theme['bg']); d = ImageDraw.Draw(im)
        # visible messages, stacked from top; scroll if needed
        shown = [(m, L) for m, L in zip(msgs, lay) if m['t'] <= t]
        typing = next((m for m in msgs if m['side'] == 'them' and m.get('typing') and m['t'] - m['typing'] <= t < m['t']), None)
        heights = [L[2] + 26 for _, L in shown]
        total_h = sum(heights) + (110 if typing else 0)
        y = top - max(0, total_h - (bottom - top))
        for (m, (lines, bw, bh, lh)), hh in zip(shown, heights):
            age = t - m['t']; sc = min(1.0, 0.6 + age * 4)
            me = m['side'] == 'me'
            right = (not me) if rtl else me
            x1 = (SAFE_X1 - 10) if right else (SAFE_X0 + 10 + bw)
            if m['side'] == 'note': x1 = (SAFE_X0 + SAFE_X1 + bw) / 2
            x0 = x1 - bw
            col = theme['me'] if me else theme['them']
            if m.get('color'): col = m['color']
            if y + bh > top - 40:   # the header bar is drawn over anything scrolled above the chat area
                d.rounded_rectangle((x0, y, x1, y + bh), 34, fill=col)
                yy = y + 20
                if m.get('sender'):
                    d.text((x1 - 28 - d.textlength(m['sender'], font=fS), yy), m['sender'], font=fS, fill=theme.get('sender_col', (255, 120, 120)))
                    yy += 44
                if m.get('vn'):
                    dur = m['vn']; p = min(1.0, max(0.0, (t - m['t'] - 0.6) / dur))
                    cy = y + bh / 2
                    pc = (x1 - 70) if rtl else (x0 + 70)
                    d.ellipse((pc - 40, cy - 40, pc + 40, cy + 40), fill=theme.get('vn_btn', (0, 168, 132)))
                    if 0 < p < 1: d.rectangle((pc - 14, cy - 18, pc - 4, cy + 18), fill=(255, 255, 255)); d.rectangle((pc + 4, cy - 18, pc + 14, cy + 18), fill=(255, 255, 255))
                    else: d.polygon([(pc - 12, cy - 20), (pc - 12, cy + 20), (pc + 20, cy)], fill=(255, 255, 255))
                    rng = np.random.default_rng(11); nb = 34
                    wx0, wx1 = (x0 + 40, x1 - 130) if rtl else (x0 + 130, x1 - 40)
                    for k in range(nb):
                        bx = wx0 + k * (wx1 - wx0) / nb
                        hgt = 8 + rng.random() * 46
                        frac = (k / nb) if not rtl else (1 - k / nb)
                        on = frac <= p
                        d.rounded_rectangle((bx, cy - hgt / 2, bx + 7, cy + hgt / 2), 3, fill=(120, 220, 190) if on else (150, 160, 165))
                    tx = f"0:{int(dur):02d}"
                    d.text(((wx0) if rtl else (wx1 - 60), y + bh - 34), tx, font=fS, fill=(170, 180, 185))
                for l in lines:
                    lw = d.textlength(l, font=fM)
                    al = m.get('align', 'r' if rtl else 'l')
                    lx = (x1 - 28 - lw) if al == 'r' else ((x0 + x1 - lw) / 2 if al == 'c' else x0 + 28)
                    d.text((lx, yy), l, font=m.get('font_obj', fM), fill=m.get('tcol', theme['text_me'] if me else theme['text_them']))
                    yy += lh
            y += hh
        if typing:
            x1 = (SAFE_X1 - 10) if rtl else (SAFE_X0 + 190)
            d.rounded_rectangle((x1 - 180, y, x1, y + 84), 34, fill=theme['them'])
            for k in range(3):
                ph = (t * 6 + k * 0.8) % 3
                r = 11 + (4 if ph < 1 else 0)
                cx = x1 - 140 + k * 50
                d.ellipse((cx - r, y + 42 - r, cx + r, y + 42 + r), fill=theme['dots'])
        # header (bar colour fills the top as plain background; avatar, name and status inside the safe box)
        d.rectangle((0, 0, W, 375), fill=theme['bar'])
        ax0 = (SAFE_X1 - 130) if rtl else (SAFE_X0 + 10)
        d.ellipse((ax0, 235, ax0 + 120, 355), fill=theme['avatar'])
        cx = ax0 + 60
        d.ellipse((cx - 20, 260, cx + 20, 300), fill=(200, 205, 210)); d.pieslice((cx - 38, 300, cx + 38, 376), 180, 360, fill=(200, 205, 210))
        d.rectangle((0, 356, W, 375), fill=theme['bar'])
        nmax = SAFE_X1 - SAFE_X0 - 170
        fN2 = fN
        while d.textlength(title, font=fN2) > nmax and fN2.size > 30: fN2 = font(theme['font_b'], fN2.size - 4)
        nx = (ax0 - 30 - d.textlength(title, font=fN2)) if rtl else (ax0 + 150)
        d.text((nx, 245), title, font=fN2, fill=theme['name'])
        st = status(t) if callable(status) else status
        sx = (ax0 - 30 - d.textlength(st, font=fS)) if rtl else (ax0 + 150)
        d.text((sx, 312), st, font=fS, fill=theme['status'])
        # composer bar (bar colour fills the bottom as plain background)
        d.rectangle((0, 1345, W, H), fill=theme['bar'])
        d.rounded_rectangle((SAFE_X0 + 10, 1355, SAFE_X1 - 110, 1430), 38, fill=theme['field'])
        d.ellipse((SAFE_X1 - 90, 1355, SAFE_X1 - 15, 1430), fill=theme['avatar'])
        for (t0, t1, fn) in overlays:
            if t0 <= t < t1: fn(d, im, t)
        if glitch_at is not None and t >= glitch_at:
            arr = np.asarray(im).copy()
            k = int((t - glitch_at) * FPS)
            rng = np.random.default_rng(k)
            for _ in range(12):
                yb = rng.integers(0, H - 60); hb = rng.integers(10, 60); sh = rng.integers(-80, 80)
                arr[yb:yb + hb] = np.roll(arr[yb:yb + hb], sh, axis=1)
            arr[..., 0] = np.clip(arr[..., 0].astype(int) + 40, 0, 255)
            if (t - glitch_at) > 0.6:
                arr = (arr * max(0.0, 1 - (t - glitch_at - 0.6) * 1.5)).astype(np.uint8)
            im = Image.fromarray(arr); d = ImageDraw.Draw(im)
        if end_card is not None and t >= end_card[0]:
            end_card[1](d, im, t)
        proc.stdin.write(im.tobytes())
    proc.stdin.close(); proc.wait()
