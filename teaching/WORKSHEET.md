# Domain Growth Lab: student worksheet

Open `index.html` in any browser (no install, works offline). Each activity has a **Set up** button that picks the settings for you.

Temperatures are given as fractions of the critical temperature T<sub>c</sub>. For this lattice T<sub>c</sub> ≈ 2.27 J/k<sub>B</sub>, where J is the energy cost scale of one unlike-neighbour pair.

---

## 1. Order from disorder

A magnet starts hot. Every atom's spin points up or down at random. It is suddenly cooled to 0.6 T<sub>c</sub>.

**Predict** (before pressing Set up): will the picture stay random, turn one colour at once, or do something else?

> ______________________________________________

**Observe.** Describe what happens in one sentence. What happens to the energy per atom?

> ______________________________________________

**Explain.** Only atoms next to a different colour cost energy. Use this to explain why the energy falls as the patches (domains) grow.

> ______________________________________________

---

## 2. Above and below T<sub>c</sub>

Run the magnet at 1.5 T<sub>c</sub>, then 1.0 T<sub>c</sub>, then 0.6 T<sub>c</sub>.

| Temperature | Do domains keep growing? | What does the picture look like? |
|---|---|---|
| 1.5 T<sub>c</sub> | | |
| 1.0 T<sub>c</sub> | | |
| 0.6 T<sub>c</sub> | | |

Near T<sub>c</sub> the patches come in every size. Why might that make T<sub>c</sub> special?

> ______________________________________________

---

## 3. Test the Boltzmann factor

The simulation accepts an uphill move that costs energy ΔE with probability e<sup>−ΔE/kT</sup>.

At 0.8 T<sub>c</sub>, T ≈ 1.82 J/k<sub>B</sub>. Calculate by hand:

- e<sup>−4J/kT</sup> = ____________
- e<sup>−8J/kT</sup> = ____________

Run the simulation. Copy the measured values and the number of tries from the Boltzmann panel.

| ΔE | Your value | Predicted | Measured | Tries |
|---|---|---|---|---|
| 4 J | | | | |
| 8 J | | | | |

1. Why does the 8 J row need many more tries before the measured value settles down?
2. Halve the temperature to 0.4 T<sub>c</sub>. By what factor does each acceptance chance change? Why is the change bigger for 8 J?

> ______________________________________________

---

## 4. Magnet or alloy: which coarsens faster?

In a magnet an atom can simply flip. In an alloy the number of each kind of atom is fixed, so atoms can only swap places with a neighbour.

**Predict:** will the alloy coarsen faster, slower or at the same rate as the magnet? Why?

> ______________________________________________

Run each at 0.6 T<sub>c</sub>. Read the true growth exponent n (domain size ∝ t<sup>n</sup>) once it appears.

| | Exponent you measured | Theory at long times |
|---|---|---|
| Magnet | | 1/2 |
| Alloy | | 1/3 |

Your run is short and the lattice is small. Is your measurement close enough to the theory to tell the two apart? How could you make it more reliable?

> ______________________________________________

---

## 5. Does ordering break the second law?

The lattice becomes more ordered, so its own entropy falls. Run the alloy at 0.6 T<sub>c</sub> and watch the entropy panel.

1. The random 50:50 starting mix has entropy −[c ln c + (1−c) ln(1−c)] per atom (units of k<sub>B</sub>). Work it out for c = 0.5 and check it against the panel.
2. Explain why the total entropy still increases. Use ΔS<sub>total</sub> = ΔS<sub>system</sub> + ΔS<sub>surroundings</sub> and ΔS<sub>surroundings</sub> = −ΔH/T.
3. Try 1.0 T<sub>c</sub>. Why can the panel no longer prove the result? Does that mean the second law fails?

> ______________________________________________

---

## 6. Extension: how sharp does a camera need to be?

Scientists measure how fast real alloys coarsen from microscope images. Each camera pixel averages a block of atoms.

Run the magnet with the 4× camera. Watch the *camera pixels per domain* tile and both curves on the log–log graph.

1. While domains are smaller than about 2 camera pixels (shaded band), how does the camera's reading compare with the truth?
2. Once domains are several pixels across, do the two slopes agree?
3. Try 8×. Write a rule of thumb for how many pixels a domain needs.

> ______________________________________________
