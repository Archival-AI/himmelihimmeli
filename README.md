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

## Adding the missing photographs

Seven photos are listed in the manifest but not yet in `site/photos/`, so the page leaves them out. Save each one as `site/photos/<key>.jpg` with the key below, then run `python3 build.py`:

| Cutout file | Finna record | Save as |
|---|---|---|
| himmeli_001.png | museovirasto.631C063C15201AA81B3E68C5839FFE79 | 012831a3042e9bf0.jpg |
| himmeli_012.png | museovirasto.27ABD5D74747DCA7430EDFA3DE16EF69 | dd0cf3fb72a19f46.jpg |
| himmeli_013.png | museovirasto.EAD3349BDFB205A944697B8ADEBA953D | 4d3754aeaf66cc27.jpg |
| himmeli_038.png | Vapriikki …11787137288430 (negative image) | b152da2649903436.jpg |
| himmeli_175.png | Vapriikki …12523066437790 (29 Dec 2006) | 43a4c5b2a2d9c227.jpg |
| himmeli_211.png | hkm.CDE4655B-054F-455F-835D-FB8F028E3F06 | f589751b950721d5.jpg |
| himmeli_258.png | lappeenrannanmuseot.7a6a02e4-4e66-4265-95d6-408fe0fee277 | 1a63985d5e768e10.jpg |

Use the whole photograph, not the cutout: the page draws the outline from the manifest coordinates on top of it, so the photo must keep its original proportions.

## Editing

- Text and colours: `source/template.html` (colours are at the top of the first `<style>`; mint glow `0xa9fcb7` and pink `#ff7be0` in the script).
- Finding titles and notes: the `G` list in `source/make_data.py`.
- Then run `python3 build.py`.

## Licence and credits

All photographs are CC BY 4.0. Each popup shows the required credit (photographer, collection where required, institution, Finna link, licence), and the full list is in "Image credits" at the bottom of the page. Keep those credits if you change the layout.
