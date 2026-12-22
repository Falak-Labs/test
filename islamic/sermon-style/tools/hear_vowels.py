"""Hear the hadith clips with speech models that write Arabic vowel marks, or phonemes (runs on a GitHub runner).

  python3 hear_vowels.py ENGINE clips_dir out.json

ENGINE  nemo    NVIDIA FastConformer Arabic with diacritics (two decoders: transducer and CTC)
        deepar  Whisper large-v3-turbo fine-tuned to write tashkeel (CUAIStudents/DeepAr-v2)
        cohere  Cohere transcribe fine-tuned to write full tashkeel (NAMAA-Space/Cohere-Speech-Tashkeel-2B)
        phones  phoneme recognisers without a language model (wav2vec2 xlsr-53 espeak, and CTC models of IqraEval if any load)
out.json  {"engine": .., "heard": {listener: {clip id: text}}, "errors": {listener: traceback}, "notes": {...}}
Nothing here decides anything: tools/vowel_report.py compares what was heard with the vowelled reference text.
"""
import glob, json, os, sys, time, traceback
import numpy as np, soundfile as sf

engine, clips, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
files = sorted(glob.glob(os.path.join(clips, "*.wav")))
ids = [os.path.splitext(os.path.basename(f))[0] for f in files]
res = {"engine": engine, "heard": {}, "errors": {}, "notes": {}}
print(f"{engine}: {len(files)} clips", flush=True)


def audio(f):
    y, sr = sf.read(f, dtype="float32")
    assert sr == 16000, sr
    return y if y.ndim == 1 else y.mean(1)


def guard(name, fn):
    t = time.time()
    try:
        r = fn()
        for k, v in r.items():
            res["heard"][k] = v
            print(f"--- {k}", flush=True)
            for i in ids:                                  # everything goes to the log too: it is the fallback copy
                print(i, "|", v.get(i), flush=True)
    except Exception:
        res["errors"][name] = traceback.format_exc()[-3000:]
        print(f"!!! {name} failed\n{res['errors'][name]}", flush=True)
    res["notes"][name + "_seconds"] = round(time.time() - t)
    json.dump(res, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def nemo():
    import nemo.collections.asr as nemo_asr
    m = nemo_asr.models.EncDecHybridRNNTCTCBPEModel.from_pretrained(model_name="nvidia/stt_ar_fastconformer_hybrid_large_pcd_v1.0")

    def run():
        r = m.transcribe(files, batch_size=4)
        if isinstance(r, tuple):
            r = r[0]
        return {i: (h.text if hasattr(h, "text") else str(h)) for i, h in zip(ids, r)}
    o = {"nemo_rnnt": run()}
    try:
        m.change_decoding_strategy(decoder_type="ctc")
        o["nemo_ctc"] = run()
    except Exception:
        res["errors"]["nemo_ctc"] = traceback.format_exc()[-2000:]
    return o


def whisper_like(repo, key):
    def go():
        from transformers import pipeline
        p = pipeline("automatic-speech-recognition", model=repo, device=-1)
        o = {}
        for i, f in zip(ids, files):
            t0 = time.time()
            try:
                r = p({"raw": audio(f), "sampling_rate": 16000}, generate_kwargs={"language": "arabic", "task": "transcribe", "max_new_tokens": 160, "num_beams": 1})
            except Exception:
                r = p({"raw": audio(f), "sampling_rate": 16000})
            o[i] = r["text"].strip()
            print(f"{i} ({time.time() - t0:.0f} s) | {o[i]}", flush=True)
        return {key: o}
    return go


def cohere():
    import torch
    repo = "NAMAA-Space/Cohere-Speech-Tashkeel-2B"
    try:
        from transformers import AutoProcessor, CohereAsrForConditionalGeneration as M
    except Exception:
        from transformers import AutoProcessor, AutoModelForSpeechSeq2Seq as M
    proc = AutoProcessor.from_pretrained(repo)
    model = M.from_pretrained(repo, torch_dtype=torch.float32)
    model.eval()
    o = {}
    for i, f in zip(ids, files):
        y = audio(f)
        try:
            inp = proc(y, sampling_rate=16000, return_tensors="pt", language="ar")
        except Exception:
            inp = proc(y, sampling_rate=16000, return_tensors="pt")
        with torch.no_grad():
            g = model.generate(**inp, max_new_tokens=256)
        try:
            t = proc.batch_decode(g, skip_special_tokens=True)
        except Exception:
            t = proc.decode(g, skip_special_tokens=True)
        o[i] = (t[0] if isinstance(t, (list, tuple)) else t).strip()
        print(i, "|", o[i], flush=True)
    return {"cohere_tashkeel": o}


def ctc_phones(repo, key, top=False):
    def go():
        import torch
        from transformers import AutoModelForCTC, AutoFeatureExtractor
        from huggingface_hub import hf_hub_download
        fe = AutoFeatureExtractor.from_pretrained(repo)
        model = AutoModelForCTC.from_pretrained(repo).eval()
        vocab = json.load(open(hf_hub_download(repo, "vocab.json"), encoding="utf-8"))
        inv = {v: k for k, v in vocab.items()}
        blank = model.config.pad_token_id if model.config.pad_token_id is not None else vocab.get("<pad>", 0)
        res["notes"][key + "_vocab"] = sorted(vocab, key=vocab.get)
        o, o2 = {}, {}
        for i, f in zip(ids, files):
            with torch.no_grad():
                lg = model(fe(audio(f), sampling_rate=16000, return_tensors="pt").input_values).logits[0]
            lp = torch.log_softmax(lg, -1)
            best = lp.argmax(-1).tolist()
            seq, prev = [], None
            for t, b in enumerate(best):
                if b != prev and b != blank:
                    tok = inv.get(b, "?")
                    if tok not in ("<s>", "</s>", "<unk>", "<pad>"):
                        # the two runners-up at this frame (not the blank), to see how sure the model was
                        alt = [(inv.get(int(j), "?"), round(float(lp[t, j]), 2)) for j in lp[t].topk(4).indices if int(j) not in (b, blank)][:2]
                        seq.append([tok, round(t * 0.02, 2), round(float(lp[t, b]), 2), alt])
                prev = b
            o[i] = " ".join(s[0] for s in seq)
            o2[i] = seq
        res["notes"][key + "_detail"] = o2
        return {key: o}
    return go


def iqra():
    """Arabic phoneme models of the IqraEval challenge: list what the organisation publishes and try the CTC ones."""
    from huggingface_hub import HfApi
    api = HfApi()
    ms = sorted(api.list_models(author="IqraEval"), key=lambda m: -(getattr(m, "downloads", 0) or 0))
    res["notes"]["iqraeval_models"] = [[m.id, getattr(m, "downloads", None), getattr(m, "library_name", None)] for m in ms]
    print("IqraEval models:", res["notes"]["iqraeval_models"], flush=True)
    done = 0
    for m in ms:
        if done >= 3:
            break
        try:
            names = [s.rfilename for s in api.model_info(m.id).siblings]
            res["notes"]["files_" + m.id] = names[:40]
            if "vocab.json" not in names or "config.json" not in names:
                continue
            before = set(res["heard"])
            guard("iqra_" + m.id, ctc_phones(m.id, "iqra_" + m.id.split("/")[-1]))
            done += len(set(res["heard"]) - before)
        except Exception:
            res["errors"]["iqra_" + m.id] = traceback.format_exc()[-1500:]
    return {}


if engine == "nemo":
    guard("nemo", nemo)
elif engine == "deepar":
    guard("deepar", whisper_like("CUAIStudents/DeepAr-v2", "deepar_v2"))
elif engine == "cohere":
    guard("cohere", cohere)
elif engine == "phones":
    guard("xlsr_espeak", ctc_phones("facebook/wav2vec2-xlsr-53-espeak-cv-ft", "xlsr_espeak"))
    guard("iqra", iqra)
else:
    sys.exit(f"unknown engine {engine}")
json.dump(res, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("errors:", list(res["errors"]), flush=True)
