# Domain Growth Lab: teacher notes

A single web page (`index.html`) that simulates a magnet and a binary alloy being cooled suddenly. It runs in any modern browser, needs no install or sign-in, sends no data anywhere and works offline once saved. It suits a projector demo (10 minutes) or a computer-room lesson (50 minutes), and works on a phone or tablet.

**Who made it.** Django Thompson, as part of an independent research project on how alloys coarsen. An AI assistant (Claude) wrote most of the code. Automated tests (`tests/check_page.js`) check the energy rules against a brute-force recount, check that the alloy keeps its atom count exactly, and check measured acceptance rates against the Boltzmann factor. It has not yet been trialled in a classroom. Feedback is very welcome.

## What the model is

- A square grid of atoms. Each is one of two kinds (spin up/down for the magnet, orange/cream atoms for the alloy).
- Each unlike-neighbour pair costs energy J. Like pairs save J. That is the whole energy rule (the 2D Ising model).
- The computer picks an atom at random and proposes a change. **Magnet:** flip it. **Alloy:** swap it with a random neighbour, so the amount of each kind never changes.
- Downhill changes always happen. An uphill change costing ΔE happens with probability e<sup>−ΔE/k<sub>B</sub>T</sup> (the Metropolis rule).
- One *sweep* means as many attempts as there are atoms. It is the unit of time.
- The critical temperature T<sub>c</sub> = 2J / (k<sub>B</sub> ln(1+√2)) ≈ 2.27 J/k<sub>B</sub> is an exact result (Onsager, 1944).

## Specification links

These are the closest links I found. Spec codes were checked against published revision guides, not the board PDFs, so please confirm them against your current specification.

| Course | Spec point | Activity |
|---|---|---|
| OCR A-level Physics B (Advancing Physics), H557 | Module 5.2 Matter: the Boltzmann factor e<sup>−ε/kT</sup> and activation processes | 3, 2 |
| AQA A-level Chemistry, 7405 | 3.1.8 Thermodynamics (A-level only): entropy, ΔS, ΔG = ΔH − TΔS | 5 |
| OCR A-level Chemistry A, H432 | 5.2.2 Enthalpy and entropy | 5 |
| AQA / OCR A-level Physics (7408 / H556) | Thermal physics: k<sub>B</sub>T as the typical thermal energy (a looser link) | 2, 3 |
| Undergraduate statistical mechanics | Ising model, Metropolis Monte Carlo, phase transitions, conserved vs non-conserved dynamics, t<sup>1/2</sup> vs t<sup>1/3</sup> coarsening | all |
| Materials science (undergraduate or A-level extension) | Phase separation, precipitate coarsening, microstructure imaging | 4, 6 |

## Suggested 50-minute lesson

| Time | What happens |
|---|---|
| 0–5 | Hook on the projector: activity 1. "Nobody told it to make patches." |
| 5–15 | Activity 2 in pairs. Draw out the idea of a competition between energy (order) and temperature (randomness). |
| 15–30 | Activity 3, Boltzmann factor by hand vs measured. Physics groups spend longer here. |
| 30–45 | Activity 5, entropy bookkeeping. Chemistry groups spend longer here. |
| 45–50 | Activity 4 or 6 as a stretch or homework. |

A 10-minute demo version: activity 1, then the alloy at the same temperature, then ask "why is the alloy slower?"

## Answers and talking points

**1. Order from disorder.** Patches (domains) of each colour form within a few sweeps and slowly grow. The energy per atom falls from about 0 towards −2 J. Energy only comes from walls between colours, so fewer, larger domains means less wall and less energy. The energy readout is literally a wall counter: E/N = −2J + 2J × (unlike pairs per atom).

**2. Above and below T<sub>c</sub>.** At 1.5 T<sub>c</sub> the lattice stays speckled and nothing grows. Randomness wins. At 0.6 T<sub>c</sub> domains grow until one colour fills the box or stripes form. Near 1.0 T<sub>c</sub> clusters of every size appear and change slowly ("critical slowing down"). T<sub>c</sub> is where energy and entropy are evenly matched; it is a phase transition, like the Curie temperature of iron.

**3. Boltzmann factor.** At 0.8 T<sub>c</sub>, T = 1.815 J/k<sub>B</sub>: e<sup>−4/1.815</sup> = 0.110 and e<sup>−8/1.815</sup> = 0.0122. The test run measured 0.1102 from 225,000 tries for ΔE = 4J, against 0.1104 predicted. The 8J row needs more tries because only about 1 in 80 succeeds, so the number of successes is small and noisy. (Counting error goes roughly as one over the square root of the number of successes.) Halving T to 0.4 T<sub>c</sub> (T = 0.908) gives 0.0122 and 0.000149: a factor of about 9 for 4J and about 80 for 8J. Doubling the exponent squares the factor, which is why high-energy steps are so sensitive to temperature (the same reason reaction rates depend strongly on temperature).

**4. Magnet vs alloy.** The alloy is slower. Atoms can't just change type, so material has to diffuse from shrinking regions to growing ones. Theory at long times: domain size ∝ t<sup>1/2</sup> for the magnet (Allen–Cahn) and t<sup>1/3</sup> for the alloy (Lifshitz–Slyozov). In test runs at 0.6 T<sub>c</sub>, the magnet read 0.35–0.57 (twelve runs at 96 × 96 and 128 × 128) and the alloy read 0.20–0.23 after 20,000 sweeps (six runs at 96 × 96). So a class can clearly tell the two apart, even though neither matches its long-time value. Short runs on small lattices read lower than the long-time theory, especially for the alloy. This is a good discussion of measurement uncertainty: repeat runs, a bigger lattice and longer times would all help. Professional studies average dozens of runs.

**5. Second law.** For c = 0.5 the random mix has entropy ln 2 = 0.693 k<sub>B</sub> per atom, the most the lattice could possibly lose. At 0.6 T<sub>c</sub> the energy falls by roughly 1.7–1.8 J per atom. That heat goes into the surroundings at T = 1.36 J/k<sub>B</sub>, raising their entropy by about 1.3 k<sub>B</sub> per atom, which is more than the lattice could have lost. So ΔS<sub>total</sub> > 0. This mirrors ΔS<sub>surroundings</sub> = −ΔH/T in A-level chemistry, and explains why ordering (crystallising, freezing, phase separation) can be spontaneous when it is exothermic and the temperature is low. At 1.0 T<sub>c</sub> the energy falls by less (to about −1.4 J), giving about 0.62 k<sub>B</sub> per atom to the surroundings. That is below 0.693, so this simple bound can't prove the result. The second law still holds: the lattice keeps a lot of its disorder near T<sub>c</sub>, so it loses much less than the maximum.

**6. Camera resolution.** This links to Django's research. The camera's majority vote smooths away small wiggles and small domains, so it reads domains as too big. In a test run with the 4× camera, the magnet read +70% too big at 0.7 pixels per domain, +33% at 1 pixel, and settled at about +20% from 2 pixels upwards. The key point for growth rates: while the error is shrinking (below about 2 pixels), the camera's curve rises more slowly than the truth, so the growth looks slower. Once the error settles to a roughly constant offset, the two curves run parallel and the slopes agree. A sensible rule of thumb is "at least two to three pixels per feature, more if the image is blurry". The research found a similar threshold using a different, more careful size measure, on simulations and on two real alloy image series.

## Common misconceptions to listen for

- "The program draws the patches." It doesn't. Only the energy rule and random numbers are coded.
- "Order means entropy went down, so the second law is broken." Only the system's entropy fell. Include the surroundings.
- "Higher temperature makes it order faster." Above T<sub>c</sub> it doesn't order at all. Below T<sub>c</sub>, slightly warmer can coarsen faster because walls move more easily.
- "The exponent I measured is wrong because it isn't exactly 1/2." Finite runs have systematic and random error. That is the point of activity 4.

## Technical notes and limits

- The domain size shown is the number of atoms divided by the number of unlike-neighbour pairs, roughly the distance between walls. Lone atoms surrounded by the other colour are ignored for this measure because they are thermal jiggles or dissolved atoms, not domains. The research project uses a different, correlation-based length, so numbers here will not match its published values.
- The growth exponent is a straight-line fit on the log–log graph over the last tenfold stretch of time. The fit stops once domains reach a sixth of the box, where growth stalls because the box is too small.
- The entropy panel uses a bound: the random start is the most disordered state possible, so the lattice can lose at most its starting entropy. Heat to the surroundings is summed exactly, move by move, as −ΔE/T.
- Lattice sizes 64, 96 and 128. Speed depends on the device; a school laptop runs a 96 × 96 alloy at a few hundred sweeps per second.
- One run is shown at a time. For class data, ask each group to run once and pool the exponents.
