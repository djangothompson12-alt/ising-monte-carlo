"""Growth-fit guidance for the mask resolution audit (prototype, 30 Nov 2026).

Additive only: it reads rows produced by ``research.mask_resolution_audit.measure``
and does not change the audit's own decisions or its three-pixel warning.

Why: in a post-hoc retest on real Al-Cu planes (kawasaki-review/audit_tool_retest),
the audit's three-pixel warning fired on 70% of full-resolution images and on 100%
of all coarser ones, because it also checks its own 4x copy. The flag could not
tell a safe image from an unsafe one. Two signals did track the known exponent
error: the NATIVE image's pixels per domain, and the length change at the
audit's own 2x reduction.

Units: pixels per domain = mean directional half-height correlation length /
pixel size (the brief's unit; no sqrt(2)). Bands come from simulations and two
real 3D datasets followed over time; they are a working guide, not a standard.
"""
from __future__ import annotations
import math

BANDS = ((1.0, "unreliable", "growth exponents read clearly too slow (-0.05 to -0.16 in every dataset tested)"),
         (2.0, "caution", "about -0.01 to -0.025 in a fitted growth exponent"),
         (4.0, "ok if sharp", "about -0.001 to -0.010 if sharp; check again if blur is half a pixel or more"),
         (math.inf, "ok", "about 0.01 or less, even with up to one pixel of blur"))


def band(pixels_per_domain: float, blur_px: float = 0.0) -> tuple[str, str]:
    if not math.isfinite(pixels_per_domain):
        return "not measurable", "no half-height crossing; the length is undefined"
    for upper, name, meaning in BANDS:
        if pixels_per_domain < upper:
            if name == "ok if sharp" and blur_px >= 0.5:
                return "check (blurry)", "blur of half a pixel or more gave -0.006 to -0.04 here"
            if name == "ok" and blur_px > 1.0:
                return "check (very blurry)", "blur above one pixel was not tested"
            return name, meaning
    raise AssertionError


def growth_fit_guidance(native: dict, half: dict, pixel_size: float, blur_px: float = 0.0) -> dict:
    """Guidance from the native row (factor 1) and the audit's 2x row (factor 2)."""
    if native.get("factor") != 1 or half.get("factor") != 2:
        raise ValueError("need the factor-1 and factor-2 rows")
    ppd = native["length"] / pixel_size if math.isfinite(native["length"]) else math.nan
    name, meaning = band(ppd, blur_px)
    change = (100.0 * (half["length"] / native["length"] - 1.0)
              if math.isfinite(half["length"]) and math.isfinite(native["length"]) and native["length"] > 0
              else math.nan)
    # Retest: 2x change of about +1-2% went with errors near 0; +6% with -0.010; +15% with -0.025.
    if not math.isfinite(change):
        sensitivity = "not measurable at 2x"
    elif abs(change) < 3.0:
        sensitivity = "low (2x change under 3%)"
    elif abs(change) < 10.0:
        sensitivity = "moderate (2x change 3-10%): early-stage fits may be off by about 0.01"
    else:
        sensitivity = "high (2x change 10% or more): treat a fitted exponent as biased low"
    return dict(native_pixels_per_domain=ppd, growth_fit_band=name, band_meaning=meaning,
                length_change_at_2x_percent=change, resolution_sensitivity=sensitivity,
                note="Static check on one image. To check a fitted exponent, run it on the earliest "
                     "(smallest-domain) image of the series; this is a warning, not an error estimate.")
