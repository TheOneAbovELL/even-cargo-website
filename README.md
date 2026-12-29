# Even Cargo website: Homepage and Our Impact

Two responsive pages built with plain HTML, CSS and JavaScript. No framework and no dependencies.

Live site: https://theoneabovell.github.io/even-cargo-website/

- `index.html`: Homepage (8 sections)
- `impact.html`: Our Impact (10 sections)

## Run it

Open `index.html` in a browser, or serve the folder:

    python -m http.server 8000

## Edit it

- Page content and layout: edit `build.py`, then run `python build.py`. It writes both HTML files, so the header and footer are kept in one place.
- Women's stories: fill in `stories.js`.
- Styles: `styles.css`.

## Approach

- Colours taken from the Even Cargo logo. Type is Anek Latin, from the Indian foundry Ek Type.
- A dashed "route" line marks anything that happens in sequence: the journey and the six-step employment model.
- Women reached through Mahila Rozgar Maah are labelled separately from women placed.
- The four mobility statistics are drawn as 100 figures each, and the employment model has a clickable six-stop ride.
- Keyboard focus, skip link, text alternatives and reduced-motion support are included.
- Link previews, a contact panel that works without an email app, and a phone menu that still works without JavaScript.

## Content still needed from Even Cargo

- **Stories:** photo, narrative and quote for each of the 11 women. No text has been written on their behalf.
- **Cities:** the full list of 18. The 13 shown come from the current website's map and the story locations.
- **Map:** the map image is the one on the current website and marks 10 cities. An updated map is needed.
- **Partners:** approved logos for government and development partners. The logos shown are those on the current website.
- **Photographs:** higher-resolution originals. The photos and logos in `images/` are copies from evencargo.in and remain Even Cargo's.
