FROM grafana/grafana:10.0.0

# Copy provisioning (datasource + dashboards configurations)
COPY provisioning /etc/grafana/provisioning

# Copy dashboards JSON
COPY dashboards /etc/grafana/provisioning/dashboards

# Copy GeoJSON (YOUR FOLDER IS grafana/geojson)
COPY geojson /usr/share/grafana/public/geojson
