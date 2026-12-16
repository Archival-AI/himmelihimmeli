# Himmelihimmeli: Onto holiday page

An interactive 3D himmeli. Each glowing piece is an archival photograph of a himmeli found in Finnish collections; older finds hang higher.

## Folder

```
site/                  ← upload this folder as-is; it is the whole website
  index.html           page, styles, script, logo and finding data in one file
  photos/*.jpg         archive photographs, resized to max 1400 px
data/
  manifest_corrected.json   corrected metadata (checked against Finna, 16 Dec 2026)
  SOURCES_corrected.csv     same data as a spreadsheet
source/                ← only needed to rebuild index.html
  template.html, make_data.py, fix_manifest.py, logo_b64.txt
build.py               rebuilds site/index.html
```

## Hosting

`site/` is a plain static site. Put it on any static host (Netlify, Vercel, GitHub Pages, Cloudflare Pages, or your own server) and open `index.html`.

- The page loads three.js 0.160.0 from cdn.jsdelivr.net and the Questrial font from Google Fonts, so visitors need internet access. To self-host these, download them and change the URLs in the `importmap` and the font `<link>`.
- To test locally, run `python3 -m http.server` inside `site/` and open http://localhost:8000. Opening the file directly from disk may block the 3D scripts in some browsers.

## Links to a single finding

Add `#find-<id>` to the page URL to open that finding directly. Use these in the emails, one per recipient:

`#find-1913` `#find-1914` `#find-1936` `#find-1960` `#find-1965` `#find-1969` `#find-1976` `#find-1987` `#find-1990` `#find-2006`


## Editing

- Text and colours: `source/template.html` (colours are at the top of the first `<style>`; mint glow `0xa9fcb7` and pink `#ff7be0` in the script).
- Finding titles and notes: the `G` list in `source/make_data.py`.
- Then run `python3 build.py`.

## Licence and credits

All photographs are CC BY 4.0. Each popup shows the required credit (photographer, collection where required, institution, Finna link, licence), and the full list is in "Image credits" at the bottom of the page. Keep those credits if you change the layout.
