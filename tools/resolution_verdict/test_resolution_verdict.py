import numpy as np
from resolution_verdict import check, worst, pixels_per_domain

def stripes(width, n=256):
    x = (np.arange(n) // width) % 2 == 0
    return np.tile(x, (n, 1))

def blobs(scale, n=256, seed=0):
    rng = np.random.default_rng(seed); f = np.fft.fft2(rng.standard_normal((n, n)))
    k = np.hypot(*np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(n)))
    return np.real(np.fft.ifft2(f * np.exp(-(k * scale) ** 2))) > 0

def test_large_domains_safe():
    assert check(blobs(40))["verdict"] == "SAFE"

def test_tiny_domains_risky():
    assert check(blobs(1.5))["verdict"] == "RISKY"

def test_uniform_image_risky():
    assert check(np.zeros((64, 64), bool))["verdict"] == "RISKY"

def test_blur_blocks_safe_when_small():
    b = blobs(15)
    r0, r1 = check(b), check(b, blur=0.7)
    assert 3 <= r0["px"] < 4 and r0["change_percent"] < 3 and r0["verdict"] == "SAFE"
    assert r1["verdict"] == "BORDERLINE"

def test_very_blurry_never_safe():
    assert check(blobs(40), blur=1.5)["verdict"] != "SAFE"

def test_worst():
    assert worst(["SAFE", "RISKY", "BORDERLINE"]) == "RISKY"
    assert worst(["SAFE", "SAFE"]) == "SAFE"

def test_px_increases_with_scale():
    assert pixels_per_domain(blobs(30)) > pixels_per_domain(blobs(10)) > pixels_per_domain(blobs(3))
