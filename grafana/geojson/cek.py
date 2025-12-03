import json
import os
g = json.load(open("grafana/geojson/jakarta.geojson"))
print([f["properties"]["name"] for f in g["features"]])

