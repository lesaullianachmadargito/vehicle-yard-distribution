# Gudang pusat dan pengiriman unit ke 22 cabang

Halaman: https://lesaullianachmadargito.github.io/vehicle-yard-distribution/

Gudang kendaraan di Karawang mengirim 3.395 unit ke 22 cabang di Jawa dalam 24 minggu dan 693 perjalanan. Semua data berasal dari simulasi.

## Temuan

- 80% unit tiba sesuai janji. Dari 3,9 hari, 2,0 hari habis untuk menunggu truk.
- 124 truk berangkat dengan tiga unit atau kurang.
- Dalam 30 kali percobaan, menggabung cabang sejalur menaikkan ketepatan dari 77% ke 98% dengan 12% lebih sedikit perjalanan. Tambahan tiga truk hanya mencapai 84%.
- 11% unit tidak berada di petak yang tertulis, dan 51 dari 75 kerusakan baru terlihat di cabang.

## Isi

| Berkas | Isi |
|---|---|
| `python/simulasi.py` | Data 24 minggu dan uji enam cara, masing-masing 30 kali |
| `sql/angka.sql`, `python/angka.py` | Kueri DuckDB untuk semua angka |
| `files/buku-kerja-distribusi.xlsx` | Kinerja, cabang, rencana berangkat, audit lokasi, periksa unit; 1.053 rumus |
| `index.html` | Peta, hasil uji, dan lembar periksa unit yang bisa diisi dan diunduh |

```
python python/simulasi.py
python python/angka.py
python python/buat_excel.py
python python/buat_halaman.py
```

## Batasan

Permintaan, ongkos, dan pengangkut adalah anggapan. Jarak dihitung dari titik kota. Garis pantai dari Natural Earth (domain publik).
