-- ================================
-- CEK IR (Incidence Rate)
-- ================================
SELECT 
    dbd.provinsi,
    dbd.kabupaten_kota,
    dbd.tahun,
    dbd.jumlah_kasus,
    pop.jumlah_penduduk,
    (dbd.jumlah_kasus::FLOAT / NULLIF(pop.jumlah_penduduk, 0)) * 100000 AS incidence_rate
FROM proc_dbd_cases dbd
LEFT JOIN proc_population pop USING(provinsi, kabupaten_kota)
ORDER BY incidence_rate DESC
LIMIT 20;


-- ================================
-- CEK NORMALISASI (min–max)
-- ================================
WITH base AS (
    SELECT 
        dbd.provinsi,
        dbd.kabupaten_kota,
        dbd.tahun,
        (dbd.jumlah_kasus::FLOAT / NULLIF(pop.jumlah_penduduk, 0)) * 100000 AS ir
    FROM proc_dbd_cases dbd
    LEFT JOIN proc_population pop USING(provinsi, kabupaten_kota)
)
SELECT *,
    (ir - MIN(ir) OVER()) / 
    (MAX(ir) OVER() - MIN(ir) OVER() + 1e-9) AS norm_ir
FROM base
LIMIT 20;


-- ================================
-- CEK RISK SCORE DI FACT TABLE
-- ================================
SELECT 
    provinsi,
    kabupaten_kota,
    tahun,
    risk_score,
    kategori_risiko
FROM fakta_dbd_iklim
ORDER BY risk_score DESC
LIMIT 20;