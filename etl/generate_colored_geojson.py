import json
import pandas as pd
import os

BASE_GEOJSON = "/app/grafana/geojson/jakarta.geojson"
FACTA_DATA = "/app/analytics_layer/fakta_dbd_iklim.csv"
OUTPUT_DIR = "/app/grafana/geojson/colored"

def risk_to_color(value):
    v = max(0, min(1, float(value)))
    r = int(255 * v)
    g = int(255 * (1 - v))
    b = 60
    return f"#{r:02x}{g:02x}{b:02x}"

def generate_geojson_for_all():
    df = pd.read_csv(FACTA_DATA)

    with open(BASE_GEOJSON, "r") as f:
        base_geo = json.load(f)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    unique_years = sorted([int(x) for x in df["tahun"].unique()])
    unique_months = sorted([int(x) for x in df["bulan"].unique()])

    for year in unique_years:
        for month in unique_months:

            df_subset = df[(df["tahun"] == year) & (df["bulan"] == month)]
            if df_subset.empty:
                continue

            score_map = {
                str(r["kabupaten_kota"]): float(r["risk_score"])
                for _, r in df_subset.iterrows()
            }

            geo = json.loads(json.dumps(base_geo))

            for feature in geo["features"]:
                name = str(feature["properties"]["name"])

                if name in score_map:
                    score = float(score_map[name])

                    feature["properties"]["fill"] = risk_to_color(score)
                    feature["properties"]["fill-opacity"] = 0.85
                    feature["properties"]["stroke"] = "#000000"
                    feature["properties"]["stroke-width"] = 1

                    # CAST semua numerik ke tipe Python native
                    feature["properties"]["risk_score"] = float(score)
                    feature["properties"]["tahun"] = int(year)
                    feature["properties"]["bulan"] = int(month)

            output_path = f"{OUTPUT_DIR}/jakarta_colored_{year}_{month}.geojson"

            with open(output_path, "w") as f:
                json.dump(geo, f)

            print(f"[OK] {output_path}")

    print("[DONE] All colored GeoJSON generated!")
