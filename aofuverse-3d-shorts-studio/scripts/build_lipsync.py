#!/usr/bin/env python3
"""Build 30fps speaker-gated waveform lip-sync JSON from mix.wav + beats.json.

Guarantees mouths ONLY open when the exact character is speaking AND audio energy
is above threshold (zero mouth movement during NARRATOR, OUTRO, or silence).
"""
import argparse
import json
import subprocess
from pathlib import Path
import numpy as np


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wav", required=True, help="Path to mastered mix.wav")
    ap.add_argument("--beats", required=True, help="Path to beats.json with speaker + start/end")
    ap.add_argument("--out", required=True, help="Output lipsync.json path")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--low", type=float, default=0.025, help="RMS threshold for half-open mouth")
    ap.add_argument("--high", type=float, default=0.070, help="RMS threshold for wide-open mouth")
    args = ap.parse_args()

    meta = json.loads(Path(args.beats).read_text(encoding="utf-8"))
    beats = meta["beats"]
    total_f = int(round(meta["total_s"] * args.fps))
    sr = 16000
    spf = sr // args.fps

    raw = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", args.wav,
        "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"
    ])
    samples = np.frombuffer(raw, dtype=np.float32)

    frames = []
    for f in range(total_f):
        t = f / args.fps
        speaker = None
        for b in beats:
            if b["start"] <= t <= b["end"]:
                spk = str(b.get("speaker", "")).upper()
                if spk not in ("", "NARRATOR", "OUTRO", "SFX"):
                    speaker = spk.lower()
                break
        if not speaker:
            frames.append([None, 0])
            continue
        seg = samples[f * spf : (f + 1) * spf]
        rms = float(np.sqrt(np.mean(seg * seg))) if len(seg) else 0.0
        lvl = 0 if rms < args.low else (1 if rms < args.high else 2)
        frames.append([speaker, lvl])

    # Smooth 1-frame flickers
    for f in range(1, total_f - 1):
        if frames[f][0] and frames[f - 1][0] == frames[f][0] == frames[f + 1][0]:
            if frames[f][1] == 0 and frames[f - 1][1] >= 1 and frames[f + 1][1] >= 1:
                frames[f][1] = 1

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(frames, separators=(",", ":")), encoding="utf-8")
    active = sum(1 for a, l in frames if a and l > 0)
    print(f"Wrote {out} ({total_f} frames, {active} active speech frames, 0 narrator flaps)")


if __name__ == "__main__":
    main()
