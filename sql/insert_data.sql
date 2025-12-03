INSERT INTO proc_dbd_cases (tahun, provinsi, kabupaten_kota, jumlah_kasus)
SELECT tahun, provinsi, kabupaten_kota, jumlah_kasus
FROM temp_import_dbd;

INSERT INTO proc_population (provinsi, kabupaten_kota, jumlah_penduduk, luas_wilayah_km2, kepadatan_penduduk)
SELECT provinsi, kabupaten_kota, jumlah_penduduk, luas_wilayah_km2, kepadatan_penduduk
FROM temp_import_population;

INSERT INTO proc_climate (tahun, bulan, provinsi, kabupaten_kota, curah_hujan_mm, suhu_c, kelembapan)
SELECT tahun, bulan, provinsi, kabupaten_kota, curah_hujan_mm, suhu_c, kelembapan
FROM temp_import_climate;
