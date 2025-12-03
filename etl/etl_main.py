import time
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError
from config import DB_CONFIG
from extract import run_extract
from transform import run_transform
from load import run_load
from generate_colored_geojson import generate_geojson_for_all
import json



def wait_for_postgres(max_retries=10, delay=3):
    print("Waiting for PostgreSQL to be ready...")

    engine_url = (
        f"postgresql://{DB_CONFIG['user']}:{DB_CONFIG['password']}"
        f"@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"
    )

    for attempt in range(1, max_retries + 1):
        try:
            print(f"[{attempt}/{max_retries}] Trying to connect to PostgreSQL...")
            engine = create_engine(engine_url)

            with engine.connect() as conn:
                print("PostgreSQL connection successful!")
                return  

        except OperationalError:
            print(f"PostgreSQL not ready, retrying in {delay} seconds...")
            time.sleep(delay)

    raise Exception("ERROR: PostgreSQL did not become ready after retries.")


if __name__ == "__main__":
    print("=== ETL PIPELINE STARTED ===")

    wait_for_postgres()

    print("\n[1/3] Extracting raw data...")
    run_extract()

    print("\n[2/3] Transforming data...")
    run_transform()

    print("\n[3/3] Loading data into database...")
    run_load()

    print("\nGenerating colored GeoJSON files for Grafana...")
    generate_geojson_for_all()
    
    print("\n=== ETL PIPELINE FINISHED ===")