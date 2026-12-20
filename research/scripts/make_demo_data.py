"""Create deterministic synthetic audio solely for smoke tests and tutorials.

This is NOT a Vietnamese speech corpus and must not be used as research evidence.
"""
from pathlib import Path
import argparse
import numpy as np
from backend.app.domain.services.audio.audio_io import save_audio

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--output", default="research/datasets/demo")
    p.add_argument("--sr", type=int, default=16000)
    p.add_argument("--seconds", type=float, default=3.0)
    args = p.parse_args()
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(20261220)
    n = int(args.sr * args.seconds)
    t = np.arange(n) / args.sr
    # Multi-tone synthetic signal, not speech.
    clean = (0.25*np.sin(2*np.pi*180*t) + 0.12*np.sin(2*np.pi*360*t)).astype(np.float32)
    noise = rng.normal(0, 0.035, n).astype(np.float32)
    save_audio(out/"clean_demo.wav", args.sr, clean)
    save_audio(out/"noise_demo.wav", args.sr, noise)
    save_audio(out/"noisy_demo.wav", args.sr, clean+noise)
    (out/"README.txt").write_text(
        "Synthetic multi-tone demo only. Not human speech, not Vietnamese speech data, "
        "and not suitable for scientific claims or ASR evaluation.\\n", encoding="utf-8")
    print(f"Created demo WAV files in {out}")

if __name__ == "__main__":
    main()
