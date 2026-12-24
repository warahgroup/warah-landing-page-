# WARAH AI Solutions landing page

One static page, `index.html`, with no build step. English by default, Tamil on a button.

- Text: English is in the HTML. Tamil is in the `TA` object in the script, matched by `data-t` keys.
- 3D scene: three.js 0.160.0 from jsDelivr. Camera views are in the `P` (desktop) and `M` (phone) objects.
- Form: saves to a Google Sheet once `SHEET_URL` in `index.html` is set. See `google-sheet/setup.md`.
- Hosting: GitHub Pages from the `gh-pages` branch, which holds the same files as `main`.
- With a custom domain, also change the `og:image` address in `index.html`.
