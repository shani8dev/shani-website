# shani-website

Marketing site for Shani OS — served at [shani.dev](https://shani.dev).

## Structure

- `index.html` — the homepage: how updates work, the desktop, who it is for, the downloads and the FAQ
- `features/` — every feature
- `compare/` — side by side with Windows, macOS and other Linux systems
- `enterprise/` — fleets, OEMs and partners, and how to start a pilot
- `install/` — the five install steps and the full installation guide
- `about/` — about, enterprise / OEM, the roadmap and support
- `shell/` — the Shani Shell tour (its own look: `assets/css/shell.css`, `assets/js/shell.js`)
- `assets/css/` — stylesheets
- `assets/js/script.js` — interactive behaviour (version display, mobile nav, counters)
- `ads.txt` — removed (site contains no advertising)

## Prerequisites

- Any modern web browser (Chrome, Firefox, Safari, Edge)
- A local HTTP server for testing (Python 3, Node.js, or any static file server)

## Local Development

Serve the directory (the pages use root-relative `/assets/...` paths, so opening a
file directly will not find them):

```bash
# Python 3
python -m http.server 8000

# Node.js (npx)
npx serve .
```

Then open `http://localhost:8000` in your browser.

## File Structure

```
shani-website/
  index.html            # The homepage
  features/ compare/ enterprise/ install/ about/ shell/   # one index.html each
  CNAME                 # shani.dev (custom domain for GitHub Pages)
  robots.txt            # Allows all crawlers; points to sitemap
  sitemap.xml           # Every page, kept by hand
  SECURITY.md           # Security policy
  renovate.json         # Dependency update config
  README.md
  assets/
    css/
      style.css
    js/
      script.js         # Interactivity (version display, mobile nav, counters)
    images/
      saturn-x.png      # Hero background (webp conversion kept as design source)
      gnome-screenshot.jpg / .webp
      plasma-screenshot.jpg / .webp
      logo.svg / about.svg / features.svg / og-image.svg
      favicon-*.png / apple-touch-icon.png / favicon.ico
```

## Editing Content

- Each page is plain HTML with its own copy of the header and footer (no build
  step): change them in `index.html`, then `python3 tests/check-site.py --fix`
  copies them to every page. `python3 tests/check-site.py` alone (CI runs it)
  checks that they match, that every link and `#section` lands, and that every
  page is in the sitemap and reachable from the header or footer.
- Feature descriptions live in `features/index.html`, the comparison in `compare/index.html`; download
  links in `index.html`'s `#download`; the FAQ (and its `FAQPage` JSON-LD) in `index.html`.
- Old one-page links (`shani.dev/#compare`) still work: a small script at the top
  of `index.html` sends each moved section's id on to its page. A new id on an
  inner page that people may link to belongs in that list. `features/` and
  `about/` have one too, for the sections that became `compare/` and `enterprise/`.
- Styling changes go in `assets/css/`.
- Interactive behaviour (mobile nav and counters) lives in `assets/js/script.js`.

## Conventions

- **ISO releases:** link to `downloads.shani.dev` for edition and channel selection. Keep release dates and filenames out of the homepage.
- **Images:** hero backgrounds and screenshots use `.webp`; favicons and PWA
  icons stay `.png` (broad OS-level format support). Social-crawler meta tags
  (`og:image`/`twitter:image`) deliberately keep `.jpg` — link-preview crawlers
  don't content-negotiate the way browsers do.
- **No ads:** the site contains no advertising. `ads.txt` was removed because
  nothing loads an AdSense script. Do not re-add `ads.txt` without also wiring
  an ad unit — the mismatch is silent.

## Deployment

Pushed to the `main` branch; deployed automatically via GitHub Pages at `shani.dev`.

To deploy manually:

1. Ensure all changes are committed and pushed to `main`.
2. Verify the site renders correctly by serving it locally first.
3. Push to `main` — GitHub Pages will rebuild and deploy automatically.


