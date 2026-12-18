import json, sys, os

man = json.load(open(sys.argv[1]))
photo_dir = sys.argv[2]
by_file = {im["file"]: im for im in man["images"]}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

def show_date(im):
    d, t = im.get("date"), im.get("date_type") or ""
    if not d: return "Undated"
    if "/" in d:
        a, b = d.split("/"); s = f"{a}–{b}"
    else:
        p = d.split("-")
        s = p[0] if len(p) == 1 else (f"{MONTHS[int(p[1]) - 1]} {p[0]}" if len(p) == 2 else f"{int(p[2])} {MONTHS[int(p[1]) - 1]} {p[0]}")
    if t.startswith("made"): s = f"Made {s} (estimate)" if "estimate" in t else f"Made {s}"
    if "Christmas" in t: s = "Christmas 1913"
    return s

G = [
 dict(id="1913", year=1913, when="Christmas 1913", place="Porvoo (Borgå), Teissala", en="Christmas crowns from the Anttila farm",
      note="Gabriel Nikander photographed these Christmas crowns (julkronor, the Finland-Swedish name for himmelis) from the Anttila farm in Porvoo at Christmas 1913, together with a carved roof bird. The objects are now in the Porvoo museum.",
      files=["himmeli_299_left.png"]),
 dict(id="1914", year=1914, when="1914", place="Porvoo (Borgå), Sondby", en="A Christmas table in Ed. Karlsson's Christmas room",
      note="Buns laid out in the newer style, a leg of mutton with a knife, and a wooden 'julbisin' figure on the master's bench, sprinkled with beer now and then over the holiday. The himmeli above is wired in place so it cannot turn.",
      files=["himmeli_307.png"]),
 dict(id="1936", year=1936, when="1936", place="Kauhajoki", en="Helka Mäkelä looks at a himmeli her sister made",
      note="Taken by Yrjö Yli-Vakkuri on a glass-plate negative in Kauhajoki, South Ostrobothnia.",
      files=["himmeli_184.png"]),
 dict(id="1960", year=1960, when="1960s", place="Helsinki", en="Ritva Kyytinen admiring a himmeli",
      note="The record dates this photograph only to the 1960s, so it hangs at 1960.",
      files=["himmeli_174.png"]),
 dict(id="1965", year=1965, when="6 August 1965", place="Imatra, Varpasaari", en="Topping-out party for the farm's new cowshed",
      note="A summer party, not Christmas: guests gathered in a Karelian farmhouse to celebrate the new cowshed, under a himmeli left hanging from the ceiling.",
      files=["himmeli_257.png", "himmeli_258.png"]),
 dict(id="1969", year=1969, when="1969", place="Tampere", en="Himmeli, an advertising photograph",
      note="Ensio Kauppila's advertising photograph survives both as a print and as a negative image.",
      files=["himmeli_018.png", "himmeli_038.png"]),
 dict(id="1976", year=1976, when="December 1976", place="Helsinki", en="A craft shop at Christmas",
      note="Eeva Rista photographed a craft shop's Christmas display: a table set with straw himmelis and wooden bowls.",
      files=["himmeli_206.png", "himmeli_211.png"]),
 dict(id="1987", year=1987, when="Made 1987–88", place="Jyväskylä", en="A straw himmeli, five pieces to a side",
      note="This is a museum object, so its date is when it was made rather than when it was photographed. Built from 7 cm straws, from one piece at the top until each side has five, it hung as a Christmas decoration from 1988 to 2022.",
      files=["himmeli_139.png"]),
 dict(id="1990", year=1990, when="15 February 1990", place="Kauniainen, Suomen Raamattuopisto", en="Four himmelis at the Finnish Bible Institute",
      note="Markku Hyvönen photographed four different himmelis at Suomen Raamattuopisto on one day: three by Aune Iitiä of Lappeenranta and a round one by a student named Kuisma.",
      files=["himmeli_000.png", "himmeli_001.png", "himmeli_012.png", "himmeli_013.png"]),
 dict(id="2006", year=2006, when="December 2006", place="Tampere, Amuri", en="Himmeli exhibition at Amurin Helmi",
      note="Reetta Tervakangas photographed a himmeli exhibition at Amurin Helmi in Tampere's Amuri district, on 5 and 29 December 2006.",
      files=["himmeli_168.png", "himmeli_175.png"]),
]

# Further himmelis in the same photograph that the extraction left out: box and polygon as in the manifest
EXTRA = {
 "himmeli_299_left.png": [dict(box=[0.555, 0.285, 0.85, 0.8],
    polygon=[[0.475, 0], [0.508, 0], [0.83, 0.3], [1, 0.515], [0.83, 0.69], [0.56, 0.65], [0.66, 0.806], [0.525, 1],
             [0.458, 1], [0.288, 0.825], [0.424, 0.65], [0.119, 0.709], [0, 0.495], [0.186, 0.3]])],
}

def r3(p): return [[round(a, 3), round(b, 3)] for a, b in p]

out, shown = [], 0
for g in G:
    items = []
    for f in g.pop("files"):
        im = by_file[f]
        assert im["include"], f
        if not os.path.exists(os.path.join(photo_dir, im["key"] + ".jpg")):
            continue
        ex = im.get("extraction", {})
        items.append(dict(
            f=f, k=im["key"], t=im.get("title_full") or im["title"], by=im["creator_credit"],
            inst=im["institution"] + (f" · {im['collection']}" if im.get("collection") else ""),
            rec=im["record_url"], d=show_date(im), o=im["original_size"], box=ex.get("box"),
            poly=r3(ex["polygon"]) if ex.get("polygon") else None,
            more=[dict(box=e["box"], poly=r3(e["polygon"])) for e in EXTRA.get(f, [])],
            attr=im["attribution_photo_fi"], note=im.get("description_en", ""),
        ))
    if items:
        g["items"] = items; shown += len(items); out.append(g)
print(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
print(f"{len(out)} findings, {shown} photos", file=sys.stderr)
