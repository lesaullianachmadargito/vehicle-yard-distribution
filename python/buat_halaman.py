"""Menulis data.js: angka, uji pilihan, dan garis pantai Jawa (Natural Earth 1:10 juta, domain publik)."""
import csv, json, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; A = json.load(open(R / "data" / "angka.json", encoding="utf-8"))
X = lambda b: round((b - 104.95) * 100, 1); Y = lambda l: round((-5.72 - l) * 101, 1)
peta = R / "data" / "jawa.json"
if len(sys.argv) > 1:                                   # sekali saja, dari ne_10m_land.geojson
    g = json.load(open(sys.argv[1], encoding="utf-8")); P = []
    for f in g["features"]:
        c = f["geometry"]
        for p in ([c["coordinates"]] if c["type"] == "Polygon" else c["coordinates"]):
            r = p[0]; xs, ys = [q[0] for q in r], [q[1] for q in r]
            if min(xs) > 105.05 and max(xs) < 115.75 and min(ys) > -8.95 and max(ys) < -5.7 and len(r) > 20 and not (min(xs) > 114.4): P.append("M" + "L".join(f"{X(a)} {Y(b)}" for a, b in r[::2 if len(r) > 300 else 1]) + "Z")
    json.dump(P, open(peta, "w"))
u = [{k: (v if k == "pilihan" else float(v)) for k, v in r.items()} for r in csv.DictReader(open(R / "data" / "uji_pilihan.csv", encoding="utf-8"))]
o = dict(ringkas=A["ringkas"][0], muatan=A["muatan"], jalur=A["jalur"], rusak=A["rusak"], pengangkut=A["pengangkut"], lokasi=A["lokasi"], uji=u, peta="".join(json.load(open(peta))), cabang=[dict(c, x=X(c["bujur"]), y=Y(c["lintang"])) for c in A["cabang"]], gudang=[X(107.31), Y(-6.32)])
(R / "data.js").write_text("const D=" + json.dumps(o, ensure_ascii=False, separators=(",", ":")) + ";", encoding="utf-8"); print("data.js", (R / "data.js").stat().st_size)
