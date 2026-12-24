# WARAH AI Solutions landing page

A static page: `index.html` and `img/`. English by default, Tamil on a button.

- To edit text, change `src/page.html`, where each text is written once as `[[key|English|Tamil]]`, then run `python3 src/build.py`. Do not edit `index.html` by hand, except `SHEET_URL` if you also change it in `src/page.html`.
- The turning tower is 36 rendered images (`img/f00.webp` to `f35.webp`) blended while scrolling. `src/scene.py` and `src/final.py` made them with Blender (`pip install bpy`).
- The form saves to a Google Sheet once `SHEET_URL` is set. See `google-sheet/setup.md`.
- GitHub Pages serves the `gh-pages` branch, which holds the same files as `main`.
- With a custom domain, also change the `og:image` address.
