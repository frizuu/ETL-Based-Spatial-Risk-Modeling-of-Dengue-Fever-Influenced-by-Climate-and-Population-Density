-- ==============================================
-- RAW LAYER (JSONB)
-- ==============================================
CREATE TABLE IF NOT EXISTS raw_dbd_cases (
    data JSONB,
    ingested_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS raw_population (
    data JSONB,
    ingested_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS raw_climate (
    data JSONB,
    ingested_at TIMESTAMP DEFAULT NOW()
);

-- ==============================================
-- PROCESSED LAYER (CLEANED & STRUCTURED TABLES)
-- ==============================================
CREATE TABLE IF NOT EXISTS proc_dbd_cases (
    tahun INT,
    provinsi VARCHAR(100),
    kabupaten_kota VARCHAR(100),
    jumlah_kasus INT
);

CREATE TABLE IF NOT EXISTS proc_population (
    provinsi VARCHAR(100),
    kabupaten_kota VARCHAR(100),
    jumlah_penduduk INT,
    luas_wilayah_km2 FLOAT,
    kepadatan_penduduk FLOAT
);

CREATE TABLE IF NOT EXISTS proc_climate (
    tahun INT,
    bulan INT,
    provinsi VARCHAR(100),
    kabupaten_kota VARCHAR(100),
    curah_hujan_mm FLOAT,
    suhu_c FLOAT,
    kelembapan FLOAT
);

-- ==============================================
-- ANALYTICS LAYER (FACT TABLE)
-- ==============================================
CREATE TABLE IF NOT EXISTS fakta_dbd_iklim (
    tahun INT,
    bulan INT,
    provinsi VARCHAR(100),
    kabupaten_kota VARCHAR(100),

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
    kategori_risiko VARCHAR(20)
);
