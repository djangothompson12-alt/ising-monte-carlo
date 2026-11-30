# Resolution verdict

One question: **are my images sharp enough to trust a growth exponent I fit from them?**

    pip install numpy pillow
    python resolution_verdict.py earliest_image.png --phase-value 255

Give it the earliest image of your time series (the smallest features). Output, for example:

    SAFE       t015.png: 5.1 px per domain and only 1.7% change at 2x coarser
    BORDERLINE t015.png: 2.9 px per domain (SAFE needs 3+); expect an exponent error of roughly 0.005-0.02
    RISKY      t015.png: only 1.2 px per domain; fitted exponents read too slow (by about 0.01-0.16)

Options: `--phase-value V` (the pixel value of your phase) or `--threshold T` for greyscale;
`--blur S` if your images are blurred (Gaussian sigma in pixels). Boolean `.npy` masks also work.

**What SAFE meant in testing:** in 70 held-out simulation cases called SAFE, 94% were within 0.01
of the answer from full-resolution images. See RESULTS.md. It is a resolution check only; it does not segment
images or check noise, sample size or the physics. A working guide, not a standard.
