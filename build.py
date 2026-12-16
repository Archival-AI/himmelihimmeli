"""Rebuild site/index.html from the template, the corrected manifest and the photos in site/photos.
Usage: python3 build.py
A finding's photo appears on the page only if site/photos/<manifest key>.jpg exists."""
import subprocess, sys, pathlib
root = pathlib.Path(__file__).parent
data = subprocess.run([sys.executable, root / "source/make_data.py", root / "data/manifest_corrected.json", root / "site/photos"],
                      capture_output=True, text=True, check=True)
print(data.stderr.strip())
t = (root / "source/template.html").read_text()
t = t.replace("/*LOGO*/", (root / "source/logo_b64.txt").read_text().strip()).replace("/*DATA*/", data.stdout.strip())
(root / "site/index.html").write_text(t)
print("wrote site/index.html")
