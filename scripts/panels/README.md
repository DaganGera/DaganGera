# How the panels are made

The figure, the machines, the type and the colours come from the
[portfolio](https://github.com/DaganGera/portfolio). These files stage them for the README.

1. In a checkout of the portfolio, put `panels.html` in the root and `panels.ts` in `src/`.
   In `src/gl/stage.ts`, remove the two `this.cw > 900` conditions, so that the
   turntable also appears in the narrow phone panels.
2. `pnpm dev`, then open `/panels.html?panel=hero`. Add `&m` for the phone version.
3. `node capture.mjs hero frames/hero` writes the frames (`node capture.mjs hero frames/hero-m m` for phones).
   `node film.mjs frames/rollcall` films the running Roll Call demo.
4. `python scripts/encode.py frames/hero hero` writes `assets/hero.avif` and the still `assets/hero.webp`.

Every size, text and timing is in the `P` table in `panels.ts`.
