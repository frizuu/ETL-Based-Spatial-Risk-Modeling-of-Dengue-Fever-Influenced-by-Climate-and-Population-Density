-- =========================================
-- STAR SCHEMA WAREHOUSE
-- =========================================

-- Dimension Table: wilayah
CREATE TABLE IF NOT EXISTS dim_wilayah (
    kode_wilayah SERIAL PRIMARY KEY,
    provinsi VARCHAR(100),
    kabupaten_kota VARCHAR(100)
);

-- Dimension Table: time
CREATE TABLE IF NOT EXISTS dim_time (
    time_key INT PRIMARY KEY,
    tahun INT,
    bulan INT,
    kuartal INT
);

-- Fact Table: fakta DBD + iklim + IR + risk score
CREATE TABLE IF NOT EXISTS fact_dbd_iklim (
    time_key INT,
    kode_wilayah INT,

    jumlah_kasus INT,
    jumlah_penduduk INT,
    curah_hujan_mm FLOAT,
    suhu_c FLOAT,
    kelembapan FLOAT,

    incidence_rate FLOAT,
    norm_ir FLOAT,
    norm_density FLOAT,
    norm_rain FLOAT,

    risk_score FLOAT,
    kategori_risiko VARCHAR(20),

    FOREIGN KEY (time_key) REFERENCES dim_time(time_key),
    FOREIGN KEY (kode_wilayah) REFERENCES dim_wilayah(kode_wilayah)
);
