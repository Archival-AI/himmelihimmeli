"""Apply verified Finna corrections to the himmeli manifest and CSV (checked 2026-12-16)."""
import json, csv, sys, copy

src, out_json, out_csv = sys.argv[1:4]
man = json.load(open(src))
LIC = "http://creativecommons.org/licenses/by/4.0/deed.fi"

def clean(s):
    return s.replace("‎", "").replace("  ", " ").strip() if isinstance(s, str) else s

MV_ETNO = "Kansatieteen kuvakokoelma"
FIX = {
 # Kauniainen 1990: four different himmelis at Suomen Raamattuopisto
 "himmeli_000.png": dict(collection=MV_ETNO, finna_identifier="KK5591:2", date="1990-02-15", date_type="photographed",
    place="Kauniainen, Suomen Raamattuopisto",
    description_en="Straw himmeli made by Aune Iitiä of Lappeenranta, 63 × 63 cm at its widest, with 7 cm cube edges. Photographed in a corridor of Suomen Raamattuopisto (the Finnish Bible Institute) before it was moved to attic storage for the summer."),
 "himmeli_001.png": dict(collection=MV_ETNO, finna_identifier="KK5591:4", date="1990-02-15", date_type="photographed",
    place="Kauniainen, Suomen Raamattuopisto",
    description_en="Straw himmeli made by Aune Iitiä of Lappeenranta; its largest cube has 20 cm sides. It hung in the entrance hall of Suomen Raamattuopisto and was to be moved to attic storage for the summer."),
 "himmeli_012.png": dict(collection=MV_ETNO, finna_identifier="KK5591:3", date="1990-02-15", date_type="photographed",
    place="Kauniainen, Suomen Raamattuopisto",
    description_en="Straw himmeli made by Aune Iitiä of Lappeenranta; its large central cube has 43 cm sides. Photographed in the dining hall of Suomen Raamattuopisto."),
 "himmeli_013.png": dict(collection=MV_ETNO, finna_identifier="KK5591:6", date="1990-02-15", date_type="photographed",
    place="Kauniainen, Suomen Raamattuopisto",
    description_en="Round straw himmeli, 27 cm across and 50 cm tall, with ears of grain on the top and bottom rings. Made by a student named Kuisma and still hanging in the maker's room at Suomen Raamattuopisto."),
 # Tampere 1969
 "himmeli_018.png": dict(collection=None, date="1969", date_type="photographed", place="Tampere"),
 "himmeli_038.png": dict(collection=None, date="1969", date_type="photographed", place="Tampere"),
 # Jyväskylä object record: date is when the himmeli was made
 "himmeli_139.png": dict(creator_credit="Suhonen, Sirpa, kuvaaja", date="1987/1988", date_type="made (estimate)",
    place="Jyväskylä",
    subjects=[["himmelit"], ["olkityöt"], ["joulukoristeet"], ["koriste-esineet"], ["askartelu"]],
    description_en="Object record, not a dated photograph. Straw himmeli made in Jyväskylä around 1987–88 and used as a Christmas decoration from 1988 to 2022. Built from 7 cm straws, starting from one piece and growing until each side has five; 47 cm high."),
 # Tampere 2006
 "himmeli_168.png": dict(date="2006-12-05", date_type="photographed", place="Tampere, Amuri, Satakunnankatu"),
 "himmeli_175.png": dict(date="2006-12-29", date_type="photographed", place="Tampere, Amuri, Satakunnankatu"),
 # Kauhajoki 1936
 "himmeli_184.png": dict(collection=MV_ETNO + " (Yrjö Yli-Vakkurin kokoelma)", finna_identifier="KK6536:119",
    date="1936", date_type="photographed", place="Kauhajoki",
    description_en="Glass-plate negative, 12 × 9 cm."),
 # Helsinki 1960s
 "himmeli_174.png": dict(collection=MV_ETNO + " (Pekka Kyytisen kokoelma)", date="1960/1969", date_type="photographed", place="Helsinki"),
 # Helsinki City Museum, December 1976
 "himmeli_206.png": dict(institution="Helsingin kaupunginmuseo", date="1976-12", date_type="photographed", place="Helsinki"),
 "himmeli_211.png": dict(institution="Helsingin kaupunginmuseo", date="1976-12", date_type="photographed", place="Helsinki"),
 # Imatra: exact date from Finna
 "himmeli_257.png": dict(institution="Etelä-Karjalan museo", year="1965", date="1965-08-06", date_type="photographed",
    place="Imatra, Pässiniemi, Varpasaari"),
 "himmeli_258.png": dict(institution="Etelä-Karjalan museo", year="1965", date="1965-08-06", date_type="photographed",
    place="Imatra, Pässiniemi, Varpasaari",
    description_en="Second from the left is the writer Hilja Valtonen; a stuffed pike sits in a display case."),
 # SLS: the print is image 1; image 2 is the back of the card
 "himmeli_299_left.png": dict(image_index=1, date="1913-12", date_type="photographed (Christmas 1913)",
    place="Porvoo (Borgå), Teissala",
    description_en="Christmas crowns from the Anttila farm in Porvoo, photographed in Teissala at Christmas 1913, with a roof bird from Strömsberg and a board with a cross ornament from a door in Liljendal, Eskilom. The objects are now in the Porvoo museum.",
    image_index_note="Changed from 2 to 1: the cutout's source size (4000×2916) matches the print; image 2 is the back of the card. Open image_url to confirm."),
 "himmeli_307.png": dict(image_index=1, date="1914", date_type="photographed",
    place="Porvoo (Borgå), Sondby",
    title_full="SLS 240_57 Julbord i Ed. Karlssons julstuga (1914)",
    description_en="A Christmas table in Ed. Karlsson's Christmas room. The buns are laid out in the newer style; on the left is a leg of mutton with a knife. Behind the table, on the master's bench, stands a wooden 'julbisin' figure, used in Pellinge and sprinkled with beer now and then over the holiday. The crown (himmeli) is wired in place so it cannot turn.",
    image_index_note="Changed from 2 to 1: the cutout's source size (4000×2805) matches the print; image 2 is the back of the card. Open image_url to confirm."),
 # Excluded: no date on Finna
 "himmeli_025.png": dict(include=False, exclude_reason="No date in the Finna record (object record, Koskipirtti ja Museotalo).", date=None, date_type=None),
 "himmeli_188_left.png": dict(include=False, exclude_reason="No date in the Finna record.", collection=MV_ETNO, finna_identifier="KK2330:2", date=None, date_type=None),
 "himmeli_189.png": dict(include=False, exclude_reason="No date in the Finna record; catalogued as a Christmas-tree ornament, not a himmeli.", date=None, date_type=None),
 "himmeli_190.png": dict(include=False, exclude_reason="No date in the Finna record (colour slide).", collection="Historian kuvakokoelma", finna_identifier="HK7137:1246", date=None, date_type=None),
}

def credit_line(im, modified):
    who = im["creator_credit"]
    parts = [p for p in [who, im.get("collection"), im["institution"]] if p]
    s = "Kuva: " + " / ".join(parts) + f". Finna: {im['record_url']}. CC BY 4.0: {LIC}."
    if modified:
        s += " Muokattu: tausta poistettu ja kuva rajattu."
    return s

out = copy.deepcopy(man)
for im in out["images"]:
    f = im["file"]
    for k in ("title",):
        im[k] = clean(im[k])
    im["creator_credit"] = clean(im["creator_credit"])
    im.setdefault("collection", None)
    im["include"] = True
    im.update(FIX.get(f, {}))
    if im["institution"] == "SLS" or im["institution"].startswith("Svenska"):
        im["institution"] = "Svenska litteratursällskapet i Finland"
    # rebuild image URL for corrected index
    im["image_url"] = im["image_url"].split("&index=")[0] + f"&index={im['image_index']}&size=" + im["image_url"].split("&size=")[1]
    im["attribution_fi"] = credit_line(im, True)          # for the cutout PNG
    im["attribution_photo_fi"] = credit_line(im, False)   # for the unmodified archive photograph
out["corrected_at"] = "2026-12-16"
out["corrections_note"] = "Dates, places, institutions, collections and descriptions checked against the Finna record pages. Records with no date are kept but marked include=false."
json.dump(out, open(out_json, "w"), ensure_ascii=False, indent=2)

cols = ["file", "include", "exclude_reason", "title", "date", "date_type", "place", "width", "height", "creator_credit",
        "institution", "collection", "source_url", "image_url", "license", "license_url", "modification", "description_en",
        "notes", "attribution_fi", "attribution_photo_fi"]
with open(out_csv, "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
    w.writeheader()
    for im in out["images"]:
        row = {c: im.get(c) for c in cols}
        row["source_url"] = im["record_url"]
        row["description_en"] = im.get("description_en", "")
        w.writerow(row)
print("ok", sum(i["include"] for i in out["images"]), "included of", len(out["images"]))
