"""Unit dari permintaan cabang sampai serah terima. Model harian; truk, petak pemeriksaan, dan salah lokasi membatasi."""
import csv, sys
from datetime import timedelta
from math import asin, ceil, cos, radians, sin, sqrt
from pathlib import Path
import numpy as np
from asumsi import *
R = Path(__file__).resolve().parent.parent / "data"; hari = lambda i: MULAI + timedelta(days=int(i) // 6 * 7 + int(i) % 6)
def tulis(n, k, b):
    with open(R / n, "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(k); w.writerows(b)
def km(a, b): p, q, r, s = map(radians, (a[0], a[1], b[0], b[1])); return 12742 * asin(sqrt(sin((r - p) / 2) ** 2 + cos(p) * cos(r) * sin((s - q) / 2) ** 2)) * KELOK
KOTA = list(CABANG); POS = {k: v[1:3] for k, v in CABANG.items()}; JAR = {k: km(GUDANG[1:], POS[k]) for k in KOTA}; JALUR = {}
for k in KOTA: JALUR.setdefault(CABANG[k][0], []).append(k)
def rute(ks):
    ks = sorted(ks, key=lambda k: JAR[k]); t, p, tiba = 0, GUDANG[1:], {}
    for k in ks: t += km(p, POS[k]); tiba[k] = t; p = POS[k]
    return ks, tiba, t + km(p, GUDANG[1:])
hari_jalan = lambda x: max(1, ceil(x / KM_HARI))
def jalan(cara, g, truk=TRUK, pindai=False, catat=None, n=HARI):
    siap, antre, pulang, unit, trip = {k: [] for k in KOTA}, [], [], [], []; bebas = truk; salah = SALAH_PETAK_PINDAI if pindai else SALAH_PETAK
    for t in range(-18, n + 12):
        bebas += sum(x <= t for x in pulang); pulang = [x for x in pulang if x > t]; musim = 1 + .12 * sin(t / 11) + (.42 if t % 24 >= 19 else 0)
        if t < n:
            for k in KOTA:
                for _ in range(g.poisson(CABANG[k][3] * musim * SKALA)): antre.append(dict(k=k, minta=t, cari=int(g.random() < salah), batas=t + CABANG[k][4]))
        kap = PETAK_PDI
        antre.sort(key=(lambda u: u["minta"]) if cara == "penuh" else (lambda u: u["batas"] - hari_jalan(JAR[u["k"]])))
        sisa = []
        for u in antre:
            if u["minta"] >= t and t >= 0 and False: sisa.append(u); continue
            if u["cari"] and "cari_mulai" not in u: u["cari_mulai"] = t; u["cari_sampai"] = t + 1 + int(g.random() < .35)
            if u.get("cari_sampai", -99) > t or kap <= 0: sisa.append(u); continue
            kap -= 1; u["pdi"] = t; siap[u["k"]].append(u)
        antre = sisa
        def berangkat(ks, muatan):
            nonlocal bebas
            u_, tiba, tot = rute(ks); j = hari_jalan(tot) if tot > KM_HARI * .55 else 1; telat = int(g.random() < JALAN_TELAT) * (1 + int(g.random() < DUA_HARI)); bebas -= 1; pulang.append(t + j + telat); biaya = TARIF_DASAR + TARIF_KM * tot + TARIF_SINGGAH * (len(ks) - 1); no = len(trip); trip.append((no, t, " > ".join(u_), CABANG[ks[0]][0], len(muatan), round(tot), round(biaya, 3)))
            for u in muatan: u.update(muat=t, tiba=t + hari_jalan(tiba[u["k"]]) + telat - (1 if tiba[u["k"]] < 110 and not telat and g.random() < .5 else 0), trip=no); unit.append(u)
        if cara == "penuh":
            for k in sorted(KOTA, key=lambda k: min([u["minta"] for u in siap[k]] or [999])):
                while bebas > 0 and siap[k] and (len(siap[k]) >= MUAT or t - siap[k][0]["pdi"] >= TUNGGU_MAKS): m, siap[k] = siap[k][:MUAT], siap[k][MUAT:]; berangkat([k], m)
        else:
            for jal in sorted(JALUR, key=lambda j: min([u["batas"] - hari_jalan(JAR[u["k"]]) for k in JALUR[j] for u in siap[k]] or [999])):
                while bebas > 0:
                    S = sorted([u for k in JALUR[jal] for u in siap[k]], key=lambda u: u["batas"] - hari_jalan(JAR[u["k"]]))
                    if not S: break
                    if cara == "tetap" and t % 6 not in {"Barat": (0, 1, 2, 3, 4, 5), "Priangan": (0, 2, 4), "Pantura": (1, 3, 5), "Selatan": (0, 2, 4), "Timur": (1, 3, 5)}[jal]: break
                    genting = S[0]["batas"] - hari_jalan(JAR[S[0]["k"]]) - t <= SELA_BERANGKAT
                    if len(S) < MUAT and not genting: break
                    ks = [S[0]["k"]]; m = [u for u in S if u["k"] == ks[0]][:MUAT]
                    for k in sorted(JALUR[jal], key=lambda k: km(POS[ks[0]], POS[k])):
                        if k not in ks and len(m) < MUAT and len(ks) < 3 and siap[k]: tam = siap[k][:MUAT - len(m)]; m += tam; ks.append(k)
                    if len(m) < MUAT - 1 and not genting: break
                    for u in m: siap[u["k"]].remove(u)
                    berangkat(ks, m)
    U = [u for u in unit if 0 <= u["minta"] < n - 8]; T = [x for x in trip if 0 <= x[1] < n - 8]; tepat = np.mean([u["tiba"] <= u["batas"] for u in U]); q = dict(unit=len(U), tepat=tepat, hari=np.mean([u["tiba"] - u["minta"] for u in U]), muatan=np.mean([x[4] for x in T]), biaya=sum(x[6] for x in T) / sum(x[4] for x in T), trip=len(T), siap_muat=np.mean([u["muat"] - u["pdi"] for u in U]), cari_pdi=np.mean([u["pdi"] - u["minta"] for u in U]), jalan=np.mean([u["tiba"] - u["muat"] for u in U]))
    if catat is not None: pakai = {u['trip'] for u in U} | {x[0] for x in T}; catat.update(unit=U, trip=[x for x in trip if x[0] in pakai])
    return q
if __name__ == "__main__":
    c = {}; q = jalan("penuh", np.random.default_rng(BENIH), catat=c); print({k: round(float(v), 3) for k, v in q.items()}); ulang = 4 if "coba" in sys.argv else ULANGAN; out = []
    for nm, cara, tr, pin in [("Cara sekarang: tunggu penuh per cabang", "penuh", TRUK, False), ("Tambah 3 truk", "penuh", TRUK + 3, False), ("Pindai lokasi saat unit dipindah", "penuh", TRUK, True), ("Hari berangkat tetap per jalur", "tetap", TRUK, False), ("Gabung cabang sejalur, dahulukan yang mendesak", "gabung", TRUK, False), ("Gabung cabang sejalur dan pindai lokasi", "gabung", TRUK, True)]:
        X = [jalan(cara, np.random.default_rng(BENIH + 100 + r), tr, pin) for r in range(ulang)]; m = lambda k: float(np.mean([x[k] for x in X])); t = [x["tepat"] for x in X]
        out.append((nm, round(float(np.mean(t)), 4), round(float(np.quantile(t, .05)), 4), round(float(np.quantile(t, .95)), 4), round(m("hari"), 2), round(m("muatan"), 2), round(m("biaya"), 3), round(m("trip"), 1), round(m("siap_muat"), 2))); print(out[-1])
    tulis("uji_pilihan.csv", "pilihan tepat_rata tepat_p5 tepat_p95 hari_rata muatan_rata biaya_juta_per_unit perjalanan hari_menunggu_muat".split(), out)
    g = np.random.default_rng(BENIH + 7); TIPE = ["Mobil kota", "MPV 7 penumpang", "SUV ringkas", "Pikap niaga", "Van niaga"]; bar = []; pk = "Angkutan Citra,Sarana Antar Unit,Trans Gemilang".split(","); prus = [.8, 1.0, 1.9]; vendor = {x[0]: int(g.choice(3, p=[.42, .33, .25])) for x in c["trip"]}
    for i, u in enumerate(sorted(c["unit"], key=lambda u: (u["minta"], u["k"]))):
        umur = int(g.gamma(1.7, 11)) + 1; rus = next((a for a, p in RUSAK.items() if g.random() < p * (prus[vendor[u["trip"]]] if a == "di perjalanan" else 1)), ""); ketemu = "" if not rus else ("diterima dari pabrik" if rus == "datang dari pabrik" and g.random() < .62 else "sebelum dimuat" if rus != "di perjalanan" and rus != "dimuat ke truk" and g.random() < .45 else "di cabang")
        bar.append((f"U{i+1:05d}", TIPE[int(g.choice(5, p=[.24, .34, .18, .16, .08]))], u["k"], CABANG[u["k"]][0], hari(u["minta"]), hari(u["pdi"]), hari(u["muat"]), hari(u["tiba"]), u["pdi"] - u["minta"], u["muat"] - u["pdi"], u["tiba"] - u["muat"], CABANG[u["k"]][4], int(u["tiba"] <= u["batas"]), u["cari"], f"T{u['trip']:04d}", umur, int(umur > RAWAT_HARI and g.random() < .46), rus, ketemu))
    tulis("unit.csv", "unit tipe cabang jalur diminta siap dimuat tiba hari_siap hari_tunggu_muat hari_jalan janji_hari tepat salah_lokasi perjalanan umur_simpan_hari lewat_perawatan rusak_di rusak_ditemukan".split(), bar)
    tulis("perjalanan.csv", "perjalanan berangkat rute jalur unit km_pp biaya_juta pengangkut".split(), [(f"T{x[0]:04d}", hari(x[1]), *x[2:], pk[vendor[x[0]]]) for x in c["trip"]]); tulis("cabang.csv", "cabang jalur lintang bujur km janji_hari unit_per_hari".split(), [(k, v[0], v[1], v[2], round(JAR[k]), v[4], v[3]) for k, v in CABANG.items()])
