import os
import json
import pandas as pd
from datetime import datetime
from sqlalchemy import text  
from utils.db import get_engine
from utils.logger import log
from config import RAW_DIR

def load_raw_to_db(table_name, df):
    engine = get_engine()
    
    df_clean = df.astype(object).where(pd.notnull(df), None)
    
    data_json = df_clean.to_dict(orient="records")

    sql = text(f"""
        INSERT INTO {table_name} (data, ingested_at)
        VALUES (:data, :ingested_at)
    """)

    with engine.connect() as conn:
        for row in data_json:
            conn.execute(sql, {
                "data": json.dumps(row),
                "ingested_at": datetime.now()
            })
        conn.commit()

def run_extract():
    log("Starting EXTRACT step...")

    files = {
        "raw_dbd_cases": "kasus_dbd_raw.csv",
        "raw_population": "kepadatan_penduduk_raw.csv",
        "raw_climate": "iklim_raw.csv"
    }

    for table, filename in files.items():
        filepath = os.path.join(RAW_DIR, filename)

        if not os.path.exists(filepath):
            log(f"[WARNING] File not found: {filepath}")
            continue

        df = pd.read_csv(filepath)
        load_raw_to_db(table, df)
        log(f"Loaded RAW data → {table}")

    log("EXTRACT step completed.")