#!/usr/bin/env python3
"""Turn a character's pictures (made on a plain grey background) into what the v2 page plays.

usage: python3 cutout.py <model.onnx> <out_dir> <base.png> [talk1=<png>] [talk2=<png>] [blink=<png>]

  base.png    the character, mouth closed, eyes open
  talk1=      the same picture with only the mouth changed (a little open): becomes talk1.png, a patch of the mouth alone
  talk2=      the same with the mouth wide open: talk2.png
  blink=      the same picture with only the eyes changed (closed): becomes blink.png, a patch of the eyes alone
writes <out_dir>/base.png (the character cut out of its background), the patches (same size, clear everywhere
except the patch) and check.jpg (every state on a coloured ground, to look at).
The model is IS-Net (isnet-general-use.onnx) from the rembg project's releases: open, runs on the CPU."""
import sys
import cv2, numpy as np, onnxruntime as ort

model, out, base = sys.argv[1:4]
extra = dict(a.split("=", 1) for a in sys.argv[4:])


def matte(rgb):
    sess = ort.InferenceSession(model, providers=["CPUExecutionProvider"])
    h, w = rgb.shape[:2]
    x = cv2.resize(rgb, (1024, 1024), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255.0
    x = (x - 0.5).transpose(2, 0, 1)[None]
    y = sess.run(None, {sess.get_inputs()[0].name: x})[0][0, 0]
    y = (y - y.min()) / (y.max() - y.min() + 1e-9)
    return cv2.resize(y, (w, h), interpolation=cv2.INTER_LINEAR)


def read(p):
    return cv2.cvtColor(cv2.imread(p, cv2.IMREAD_COLOR), cv2.COLOR_BGR2RGB)


B = read(base)
a = matte(B)
a = np.clip((a - 0.12) / 0.76, 0, 1)                      # firm up the middle, keep soft edges
bgc = np.median(B[a < 0.02].reshape(-1, 3), axis=0) if (a < 0.02).any() else np.array([200, 200, 200.0])
af = a[..., None]
clean = np.where(af > 0.02, (B.astype(np.float32) - (1 - af) * bgc) / np.maximum(af, 0.02), B)   # take the grey out of the edges
clean = np.clip(clean, 0, 255).astype(np.uint8)


def save(path, rgb, alpha):
    al = (alpha * 255).astype(np.uint8)
    rgb = rgb.copy(); rgb[al == 0] = 0                     # nothing to keep where it is clear: a much smaller file
    cv2.imwrite(path, cv2.cvtColor(np.dstack([rgb, al]), cv2.COLOR_RGBA2BGRA), [cv2.IMWRITE_PNG_COMPRESSION, 9])


save(f"{out}/base.png", clean, a)
states = {"base": clean}


def patch(name, path, blobs):
    V = read(path)
    if V.shape != B.shape:
        V = cv2.resize(V, (B.shape[1], B.shape[0]), interpolation=cv2.INTER_LANCZOS4)
    d = np.abs(V.astype(np.int16) - B.astype(np.int16)).sum(2).astype(np.float32)
    d = cv2.GaussianBlur(d, (0, 0), 2.0)
    m = ((d > 36) & (a > 0.5)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    score = sorted(((float(d[lab == i].sum()), i) for i in range(1, n)), reverse=True)[:blobs]
    keep = np.zeros_like(m)
    for s, i in score:
        keep[lab == i] = 1
    total = float(d[m > 0].sum()) + 1e-9
    share = sum(s for s, _ in score) / total
    keep = cv2.dilate(keep, np.ones((13, 13), np.uint8))
    soft = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 4.0)
    soft = np.clip(soft * 1.35, 0, 1) * a
    vf = soft[..., None]
    vclean = np.where(af > 0.02, (V.astype(np.float32) - (1 - af) * bgc) / np.maximum(af, 0.02), V)
    vclean = np.clip(vclean, 0, 255).astype(np.uint8)
    save(f"{out}/{name}.png", vclean, soft)
    states[name] = (vclean * vf + clean * (1 - vf)).astype(np.uint8)
    ys, xs = np.nonzero(keep)
    print(f"{name}: {len(score)} patch(es), box x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()}, {share * 100:.0f}% of the change is inside; changed outside the patch: {100 * float((m > 0).sum() - (keep * m).sum()) / m.size:.2f}% of the picture")


for name, path in extra.items():                         # talk1=, talk2= (one patch: the mouth), blink= (two: the eyes)
    patch(name, path, 2 if name.startswith("blink") else 1)
ground = np.array([84, 150, 120], np.float32)
row = [(states[k].astype(np.float32) * af + ground * (1 - af)).astype(np.uint8) for k in states]
cv2.imwrite(f"{out}/check.jpg", cv2.cvtColor(np.hstack(row), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("base: cut out,", f"{100 * float((a > 0.5).mean()):.0f}% of the picture is the character")
