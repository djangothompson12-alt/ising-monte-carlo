# Held-out test results (30 Nov 2026), public summary

Rules and scoring were fixed in PROTOCOL.md and hashed before the test ran. No new simulations.

**Simulations (16 L=256, 50:50 runs, 1.5M–6M sweeps; 192 cases): all four checks pass.**

| check | rule | result |
|---|---|---|
| S1: SAFE cases within 0.01 | ≥ 90% | 94% of 70 |
| S2: bad cases (error > 0.02) called SAFE | ≤ 5% | 2% of 49 |
| S3: bad cases called RISKY | ≥ 70% | 96% of 49 |
| S4: good cases called SAFE | ≥ 30% | 55% of 121 |

Where it goes wrong: every SAFE miss came from 4× coarsening at about 3.2–3.7 px with a short
fit (a 2× span of time), with errors of both signs. Every full-window SAFE case was within 0.01.
It is cautious: many 8× cases at about 1.6 px were called RISKY although their median error was
only −0.006.

The second held-out set in PROTOCOL.md (real Al–Cu tomography, other slice orientation) passed
the checks it had enough cases for. Its numbers are held back here until the dataset's reuse
terms are confirmed.

Limits: 50:50 simulations only, sharp 2D images; blur rules carried over from earlier tests,
not re-tested; checks resolution only, not segmentation, noise, sample size or physics.
