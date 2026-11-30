"""Resolution verdict: is this segmented image sharp enough to trust a fitted growth exponent?

    python resolution_verdict.py earliest.png [more.png ...] [--phase-value 255 | --threshold 128] [--blur 0.5]

Give it the EARLIEST image of your time series (smallest domains = worst case), or all of them.
For each image it prints one word, SAFE, BORDERLINE or RISKY, and one plain reason. The series
verdict is the worst image.

How it decides (rules fixed in PROTOCOL.md before the held-out test):
  px     = pixels per domain: half-height of the two-point correlation, mean of both axes,
           image edges not wrapped.
  change = how much that length moves when the image is made 2x coarser (2x2 block mean,
           foreground if > 0.5).
  RISKY       px under 2, or change of 10% or more, or not measurable.
  SAFE        px 3 or more AND change under 3% AND sharp (blur under 0.5 px; with 0.5-1 px of
              blur SAFE needs px 4 or more; above 1 px of blur never SAFE).
  BORDERLINE  everything in between.

What SAFE means: in held-out tests (see RESULTS.md) a growth exponent fitted from images like
this was within about 0.01 of the answer from full-resolution images. It is not a guarantee:
the tool checks resolution only, not segmentation, noise, sample size or the physics.
Needs only numpy and Pillow.
"""
import argparse, sys
import numpy as np

__version__ = "1.0 (30 Nov 2026)"


def _correlations(x):
    z = x - x.mean(); var = np.mean(z * z); rmax = min(x.shape) // 2
    if var <= np.finfo(float).eps:
        return None
    out = []
    for axis in (1, 0):
        n = x.shape[axis]; f = np.fft.rfft(z, n=2 * n, axis=axis)
        corr = np.fft.irfft(abs(f) ** 2, n=2 * n, axis=axis)
        sums = corr.sum(axis=1 - axis)[:rmax + 1]; pairs = x.shape[1 - axis] * (n - np.arange(rmax + 1))
        out.append(sums / pairs / var)
    return out


def _half_height(c):
    for r in range(len(c) - 1):
        if c[r] >= .5 > c[r + 1]:
            return r + (c[r] - .5) / (c[r] - c[r + 1])
    return np.nan


def pixels_per_domain(binary):
    c = _correlations(np.asarray(binary, float))
    return np.nan if c is None else float(np.mean([_half_height(v) for v in c]))


def coarsen2(binary):
    b = np.asarray(binary, float); h, w = (b.shape[0] // 2) * 2, (b.shape[1] // 2) * 2
    return b[:h, :w].reshape(h // 2, 2, w // 2, 2).mean(axis=(1, 3)) > 0.5


def check(binary, blur=0.0):
    """Return dict(verdict, px, change_percent, reason) for one boolean image."""
    px = pixels_per_domain(binary)
    coarse = 2 * pixels_per_domain(coarsen2(binary))
    change = 100 * abs(coarse / px - 1) if np.isfinite(px) and np.isfinite(coarse) and px > 0 else np.nan
    if not np.isfinite(px) or not np.isfinite(change):
        return dict(verdict="RISKY", px=px, change_percent=change,
                    reason="domain size not measurable (too small, too few, or image nearly one phase)")
    if px < 2:
        return dict(verdict="RISKY", px=px, change_percent=change,
                    reason=f"only {px:.1f} px per domain; fitted exponents read too slow (by about 0.01-0.16)")
    if change >= 10:
        return dict(verdict="RISKY", px=px, change_percent=change,
                    reason=f"length moves {change:.0f}% when the image is made 2x coarser: resolution-sensitive")
    need = 3 if blur < 0.5 else 4
    if px >= need and change < 3 and blur <= 1:
        return dict(verdict="SAFE", px=px, change_percent=change,
                    reason=f"{px:.1f} px per domain and only {change:.1f}% change at 2x coarser")
    why = ("blur above 1 px was never tested" if blur > 1 else
           f"{px:.1f} px per domain (SAFE needs {need}+" + (" with this blur" if blur >= .5 else "") + ")"
           if px < need else f"length moves {change:.1f}% at 2x coarser (SAFE needs under 3%)")
    return dict(verdict="BORDERLINE", px=px, change_percent=change,
                reason=why + "; expect an exponent error of roughly 0.005-0.02")


ORDER = {"SAFE": 0, "BORDERLINE": 1, "RISKY": 2}


def worst(verdicts):
    return max(verdicts, key=ORDER.__getitem__)


def _load(path, phase_value, threshold):
    if path.endswith(".npy"):
        a = np.load(path)
    else:
        from PIL import Image
        im = Image.open(path)
        a = np.asarray(im if phase_value is not None else im.convert("L"))
    if a.ndim == 3:
        a = a[..., 0]
    if a.dtype == bool:
        return a
    return (a == phase_value) if phase_value is not None else (a >= threshold)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("images", nargs="+", help="segmented images (PNG/TIFF, or boolean .npy)")
    p.add_argument("--phase-value", type=int, help="pixel value of the phase to measure")
    p.add_argument("--threshold", type=float, default=128, help="grey level split if no --phase-value")
    p.add_argument("--blur", type=float, default=0.0, help="your estimate of blur (Gaussian sigma) in pixels")
    a = p.parse_args(argv)
    results = []
    for path in a.images:
        r = check(_load(path, a.phase_value, a.threshold), a.blur); results.append(r)
        print(f"{r['verdict']:10s} {path}: {r['reason']}")
    if len(results) > 1:
        print(f"\nSeries verdict: {worst([r['verdict'] for r in results])} (worst image)")
    print("Resolution only: it does not check segmentation, noise or the physics.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
