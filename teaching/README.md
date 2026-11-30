# Domain Growth Lab (teaching version)

A single-file, no-install classroom simulation of a magnet (single-spin flips) and a binary alloy (atom swaps, Kawasaki dynamics) being quenched below the critical temperature.

- `index.html` – open in any modern browser. No external scripts, works offline.
- `WORKSHEET.md` – six student activities.
- `TEACHER_NOTES.md` – spec links, a 50-minute lesson plan, answers and limits.
- `tests/check_page.js` – headless checks: energy rules vs brute force, exact atom conservation, entropy bookkeeping, measured vs predicted Boltzmann acceptance, coarsening, slope fit, mobile layout. Run with `NODE_PATH=$(npm root -g) node teaching/tests/check_page.js` (needs Playwright).

Built by Django Thompson with an AI assistant (Claude) writing most of the code. Not yet trialled in a classroom. The root `index.html` remains the research-facing Model A demo.
