import os
import pandas as pd
from utils.db import get_engine
from utils.logger import log
from config import PROCESSED_DIR, ANALYTICS_DIR

def run_load():
    log("Starting LOAD step...")

    # ========================================
    # 1. LOAD CLEANED DATA
    # ========================================
    df_kasus = pd.read_csv(os.path.join(PROCESSED_DIR, "kasus_dbd_clean.csv"))
    df_penduduk = pd.read_csv(os.path.join(PROCESSED_DIR, "kepadatan_penduduk_clean.csv"))
    df_iklim = pd.read_csv(os.path.join(PROCESSED_DIR, "iklim_clean.csv"))

    # ========================================
    # 2. JOIN SEMUA DATA
    # ========================================
    df = df_kasus.merge(
        df_iklim,
        on=["kabupaten_kota", "tahun", "bulan"],
        how="left"
    )

    df = df.merge(
        df_penduduk,
        on=["kabupaten_kota", "tahun"],
        how="left"
    )

    # ========================================
    # 3. HITUNG METRIK
    # ========================================

    # Incidence Rate (IR)
    df["incidence_rate"] = (df["kasus_dbd"] / df["penduduk"]) * 100000

    # Risk Score (kombinasi 3 faktor)
    df["risk_score"] = (
        0.6 * df["incidence_rate"] +
        0.25 * df["curah_hujan_mm"] +
        0.15 * df["kepadatan_penduduk"]
    )

    # ========================================
    # 4. SIMPAN SEBAGAI CSV ANALYTICS LAYER
    # ========================================
    output_path = os.path.join(ANALYTICS_DIR, "fakta_dbd_iklim.csv")
    df.to_csv(output_path, index=False)
    log(f"Saved analytics layer → {output_path}")

    # ========================================
    # 5. INSERT KE POSTGRESQL
    # ========================================
    engine = get_engine()
    df.to_sql(
        "fakta_dbd_iklim",
        engine,
        index=False,
        if_exists="replace"   # replace supaya bersih tiap ETL
    )
    log("Inserted into PostgreSQL → fakta_dbd_iklim")

    log("LOAD step completed.")
