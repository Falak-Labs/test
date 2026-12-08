"""Whisper SMALL on the final English mix of a build, line by line (the produce report only runs Whisper base).

    python3 -I tools/verify_mix_small.py <kit> <path to the produced english mp4>
    e.g.  python3 -I tools/verify_mix_small.py rangehood ../media/ep169-rangehood-en.mp4

Takes the audio out of the mp4, shifts every line of series/voice/<kit>.json to video time like tools/verify_mix.py
(lead 0.5 s, plus the 0.6 s fake pause from the CTA line, line 10) and prints each line, the words that differ and the
overall count. Numbers heard as digits ("15" for "fifteen") are mapped, so what is left is real.
The model is sherpa-onnx-whisper-small (small-encoder.int8.onnx, small-decoder.int8.onnx, small-tokens.txt) in
WHISPER_DIR (default /home/claude/tts/asr/sherpa-onnx-whisper-small); it is missing in a fresh sandbox: fetch it from the
k2-fsa "asr-models" release (639 MB) and extract only the *int8* and *tokens* files.  About 30 s per build.
"""
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile

import soundfile as sf
import sherpa_onnx

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = os.environ.get("WHISPER_DIR", "/home/claude/tts/asr/sherpa-onnx-whisper-small")
LEAD, PAUSE, CTA_LINE = 0.5, 0.6, 10
NUM = {"zero": "0", "one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7",
       "eight": "8", "nine": "9", "ten": "10", "eleven": "11", "twelve": "12", "fifteen": "15", "twenty": "20",
       "thirty": "30", "forty": "40", "fifty": "50", "first": "1st"}


def norm(s):
    s = s.lower().replace("’", "'")
    return [NUM.get(w, w) for w in re.findall(r"[a-z0-9']+", s)]


def main():
    kit, mp4 = sys.argv[1:3]
    wav = os.path.join(tempfile.mkdtemp(), "mix.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", mp4, "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    js = json.load(open(os.path.join(KIT, "series", "voice", kit + ".json")))
    rec = sherpa_onnx.OfflineRecognizer.from_whisper(
        encoder=f"{W}/small-encoder.int8.onnx", decoder=f"{W}/small-decoder.int8.onnx",
        tokens=f"{W}/small-tokens.txt", language="en", task="transcribe", num_threads=2)
    audio, sr = sf.read(wav, dtype="float32")
    if audio.ndim > 1:
        audio = audio.mean(axis=1)
    tot_err = tot = 0
    for ln in js["lines"]:
        shift = LEAD + (PAUSE if ln["line"] >= CTA_LINE else 0.0)
        a = audio[int(max(ln["start"] + shift - 0.05, 0) * sr): int((ln["end"] + shift + 0.05) * sr)]
        st = rec.create_stream()
        st.accept_waveform(sr, a)
        rec.decode_stream(st)
        hyp = st.result.text.strip()
        r, h = norm(ln["text"]), norm(hyp)
        sm = difflib.SequenceMatcher(a=r, b=h)
        err = sum(max(i2 - i1, j2 - j1) for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal")
        tot_err += err
        tot += len(r)
        print(f"L{ln['line']:>2} {'OK ' if err == 0 else str(err) + ' diff':7} | {hyp}")
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != "equal":
                print(f"        {op}: {' '.join(r[i1:i2])!r} -> {' '.join(h[j1:j2])!r}")
    print(f"overall word differences: {tot_err}/{tot} = {100 * tot_err / tot:.1f}%")


if __name__ == "__main__":
    main()
