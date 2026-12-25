"""Semua anggapan. Gudang, cabang, pengangkut, tarif, dan seluruh unit fiktif; nama kota hanya untuk jarak."""
from datetime import date
BENIH, MULAI, HARI, ULANGAN = 20261227, date(2026, 6, 8), 144, 30     # Senin; 24 minggu x 6 hari kerja
GUDANG = ("Karawang", -6.33, 107.32)
# kota: jalur, lintang, bujur, permintaan per hari, janji (hari kerja dari permintaan sampai tiba)
CABANG = {
    "Jakarta Timur": ("Barat", -6.24, 106.90, 3.6, 4), "Jakarta Barat": ("Barat", -6.17, 106.76, 3.1, 4), "Tangerang": ("Barat", -6.18, 106.63, 2.8, 4), "Serang": ("Barat", -6.12, 106.15, 1.3, 4), "Bogor": ("Barat", -6.59, 106.80, 2.2, 4),
    "Bandung": ("Priangan", -6.92, 107.61, 3.0, 4), "Cimahi": ("Priangan", -6.88, 107.54, 1.2, 4), "Garut": ("Priangan", -7.22, 107.90, .8, 4), "Tasikmalaya": ("Priangan", -7.33, 108.22, 1.0, 4),
    "Cirebon": ("Pantura", -6.73, 108.55, 1.4, 5), "Tegal": ("Pantura", -6.87, 109.13, .9, 5), "Pekalongan": ("Pantura", -6.89, 109.67, .8, 5), "Semarang": ("Pantura", -6.98, 110.42, 2.4, 5),
    "Purwokerto": ("Selatan", -7.42, 109.24, .9, 6), "Magelang": ("Selatan", -7.48, 110.22, .7, 6), "Yogyakarta": ("Selatan", -7.80, 110.37, 1.7, 6), "Solo": ("Selatan", -7.56, 110.83, 1.5, 6),
    "Madiun": ("Timur", -7.63, 111.52, .8, 7), "Kediri": ("Timur", -7.82, 112.01, .9, 7), "Malang": ("Timur", -7.98, 112.63, 1.6, 7), "Surabaya": ("Timur", -7.26, 112.75, 3.4, 7), "Jember": ("Timur", -8.17, 113.70, .7, 7),
}
KELOK = 1.24                       # jarak jalan terhadap garis lurus
MUAT = 6                           # unit per truk pengangkut
TRUK = 12                          # truk yang tersedia dari tiga pengangkut
KM_HARI = 430
TARIF_DASAR, TARIF_KM, TARIF_SINGGAH = 1.15, .0088, .35      # juta rupiah: per perjalanan, per km pergi-pulang, per cabang tambahan
PETAK_PDI = 27                     # unit yang bisa diperiksa dan disiapkan per hari
SALAH_PETAK, SALAH_PETAK_PINDAI = .11, .015                   # lokasi unit di sistem tidak sama dengan tempatnya
TUNGGU_MAKS = 4                    # cara sekarang: berangkat bila penuh untuk satu cabang atau sudah menunggu sekian hari
SELA_BERANGKAT = 1                 # usulan: berangkat bila sisa waktu tinggal sekian hari di atas waktu jalan
RUSAK = {"datang dari pabrik": .006, "dipindah di gudang": .005, "dimuat ke truk": .004, "di perjalanan": .006}
RAWAT_HARI = 30                    # aki dan tekanan ban unit yang disimpan
SKALA = .62                        # pengali permintaan
JALAN_TELAT, DUA_HARI = .17, .35    # perjalanan yang mundur; sebagian mundur dua hari
