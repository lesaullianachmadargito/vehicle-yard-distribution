-- ringkas
SELECT count(*) unit, avg(tepat) tepat, count(*) FILTER (tepat=0) terlambat, avg(hari_siap+hari_tunggu_muat+hari_jalan) hari, avg(hari_siap) siap, avg(hari_tunggu_muat) tunggu_muat, avg(hari_jalan) jalan, (SELECT avg(unit) FROM trip) muatan, (SELECT count(*) FROM trip) perjalanan, (SELECT sum(biaya_juta)/sum(unit) FROM trip) biaya, (SELECT count(*) FILTER (unit<=3) FROM trip) truk_setengah, avg(salah_lokasi) salah_lokasi, sum(lewat_perawatan) lewat_perawatan, count(*) FILTER (umur_simpan_hari>30) simpan30 FROM unit;
-- muatan
SELECT unit, count(*) perjalanan, avg(biaya_juta/unit) biaya_per_unit FROM trip GROUP BY 1 ORDER BY 1;
-- jalur
SELECT jalur, count(*) unit, avg(tepat) tepat, avg(hari_tunggu_muat) tunggu, avg(hari_jalan) jalan, (SELECT avg(t.unit) FROM trip t WHERE t.jalur=u.jalur) muatan, (SELECT sum(t.biaya_juta)/sum(t.unit) FROM trip t WHERE t.jalur=u.jalur) biaya FROM unit u GROUP BY 1 ORDER BY 3;
-- cabang
SELECT c.cabang, c.jalur, c.lintang, c.bujur, c.km, c.janji_hari, count(u.unit) unit, avg(u.tepat) tepat, avg(u.hari_tunggu_muat) tunggu, (SELECT avg(t.unit) FROM trip t WHERE t.rute=c.cabang) muatan FROM cabang c JOIN unit u USING(cabang) GROUP BY ALL ORDER BY tepat;
-- lokasi
SELECT salah_lokasi, count(*) unit, avg(tepat) tepat, avg(hari_siap) siap FROM unit GROUP BY 1 ORDER BY 1;
-- rusak
SELECT rusak_di, count(*) unit, count(*) FILTER (rusak_ditemukan='di cabang') baru_di_cabang FROM unit WHERE rusak_di IS NOT NULL AND rusak_di<>'' GROUP BY 1 ORDER BY 2 DESC;
-- pengangkut
SELECT pengangkut, count(DISTINCT t.perjalanan) perjalanan, count(*) unit, count(*) FILTER (u.rusak_di='di perjalanan') rusak, avg(u.tepat) tepat FROM trip t JOIN unit u USING(perjalanan) GROUP BY 1 ORDER BY 1;
-- pekan
SELECT CAST(date_trunc('week',diminta) AS DATE) pekan, count(*) unit, avg(tepat) tepat FROM unit GROUP BY 1 ORDER BY 1;
