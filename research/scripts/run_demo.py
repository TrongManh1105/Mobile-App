"""Run the DSP algorithms on synthetic demo data and save metrics/plots."""
from pathlib import Path
import json, time
import numpy as np
import matplotlib.pyplot as plt
from backend.app.domain.services.audio.audio_io import load_audio, save_audio
from backend.app.domain.services.audio.filters import (
    butterworth_highpass, spectral_subtraction, spectral_gating, wiener_filter)
from backend.app.domain.services.audio.features import stft_spectrogram, mfcc
from backend.app.domain.services.audio.metrics import mixture_snr_db, real_time_factor

ROOT = Path("research/datasets/demo")
OUT = Path("research/results/demo")
def main():
    if not (ROOT/"noisy_demo.wav").exists():
        raise SystemExit("Run: python -m research.scripts.make_demo_data first")
    sr, noisy = load_audio(ROOT/"noisy_demo.wav", target_sr=None)
    _, clean = load_audio(ROOT/"clean_demo.wav", target_sr=sr)
    _, noise = load_audio(ROOT/"noise_demo.wav", target_sr=sr)
    methods = {
        "butterworth_highpass": lambda: butterworth_highpass(noisy, sr, 80),
        "spectral_subtraction": lambda: spectral_subtraction(noisy, sr, noise),
        "spectral_gating": lambda: spectral_gating(noisy, sr, noise),
        "wiener_filter": lambda: wiener_filter(noisy, sr, noise),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    results = []
    for name, fn in methods.items():
        start = time.perf_counter(); enhanced = fn(); elapsed = time.perf_counter()-start
        save_audio(OUT/f"{name}.wav", sr, enhanced)
        results.append({
            "method": name,
            "input_snr_db": mixture_snr_db(clean, noisy-clean),
            "output_snr_db": mixture_snr_db(clean, enhanced-clean),
            "processing_seconds": elapsed,
            "audio_seconds": len(noisy)/sr,
            "rtf": real_time_factor(elapsed, len(noisy)/sr),
        })
    (OUT/"metrics.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    # Example analysis plots
    f, t, spec = stft_spectrogram(noisy, sr)
    plt.figure(figsize=(10, 4)); plt.pcolormesh(t, f, spec, shading="auto")
    plt.ylim(0, sr/2); plt.xlabel("Time (s)"); plt.ylabel("Frequency (Hz)")
    plt.title("Synthetic noisy demo - log power spectrogram"); plt.colorbar(label="dB")
    plt.tight_layout(); plt.savefig(OUT/"noisy_spectrogram.png", dpi=150); plt.close()
    coeff = mfcc(noisy, sr)
    plt.figure(figsize=(10, 4)); plt.imshow(coeff, aspect="auto", origin="lower")
    plt.xlabel("Frame"); plt.ylabel("MFCC coefficient"); plt.title("Synthetic demo MFCC")
    plt.colorbar(); plt.tight_layout(); plt.savefig(OUT/"mfcc.png", dpi=150); plt.close()
    print(json.dumps(results, indent=2))
    print("WARNING: synthetic demo is not evidence about Vietnamese speech performance.")

if __name__ == "__main__":
    main()
