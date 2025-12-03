import os
import pandas as pd
from utils.logger import log
from config import RAW_DIR, PROCESSED_DIR

def run_transform():
    log("Starting TRANSFORM step...")

    df_kasus = pd.read_csv(os.path.join(RAW_DIR, "kasus_dbd_raw.csv"))
    
    df_penduduk = pd.read_csv(os.path.join(RAW_DIR, "kepadatan_penduduk_raw.csv")) 
    df_iklim = pd.read_csv(os.path.join(RAW_DIR, "iklim_raw.csv"))

    df_kasus.rename(columns={
        "Wilayah": "kabupaten_kota",
        "Tahun": "tahun",
        "Bulan": "bulan",
        "Kasus": "kasus_dbd"
    }, inplace=True)

    df_kasus["kabupaten_kota"] = df_kasus["kabupaten_kota"].str.replace("Kab. Kep. Seribu", "Kepulauan Seribu")

    month_map = {
        "Januari": 1, "Februari": 2, "Maret": 3, "April": 4, "Mei": 5, "Juni": 6,
        "Juli": 7, "Agustus": 8, "September": 9, "Oktober": 10, "November": 11, "Desember": 12
    }
    df_kasus["bulan"] = df_kasus["bulan"].replace(month_map)

    df_penduduk.rename(columns={
        "Kabupaten/Kota": "kabupaten_kota",
        "Jumlah Penduduk (Ribu)": "penduduk",
        "Kepadatan Penduduk per km persegi (Km2)": "kepadatan_penduduk", 
        "Luas Wilayah (Km2)": "luas_km2"
    }, inplace=True)

    df_penduduk["penduduk"] = df_penduduk["penduduk"] * 1000

    df_penduduk["kabupaten_kota"] = df_penduduk["kabupaten_kota"].str.replace("Kab. Kep. Seribu", "Kepulauan Seribu")

    df_iklim.rename(columns={
        "wilayah": "kabupaten_kota",
        "curah_hujan_mm": "curah_hujan_mm"
    }, inplace=True)

    df_iklim["kabupaten_kota"] = df_iklim["kabupaten_kota"].str.replace("Kab. Kep. Seribu", "Kepulauan Seribu")

    df_kasus.to_csv(os.path.join(PROCESSED_DIR, "kasus_dbd_clean.csv"), index=False)
    df_penduduk.to_csv(os.path.join(PROCESSED_DIR, "kepadatan_penduduk_clean.csv"), index=False)
    df_iklim.to_csv(os.path.join(PROCESSED_DIR, "iklim_clean.csv"), index=False)

    log("TRANSFORM step completed.")