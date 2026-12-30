import folium
import json

# Example geographical boundaries
geo_data = {
    "type": "FeatureCollection",
    "features": [
        {
            "type": "Feature",
            "properties": {"name": "Area A"},
            "geometry": {
                "type": "Polygon",
                "coordinates": [[
                    [85.0, 27.0],
                    [85.2, 27.0],
                    [85.2, 27.2],
                    [85.0, 27.2],
                    [85.0, 27.0]
                ]]
            }
        }
    ]
}

data = {
    "Area": ["Area A"],
    "Population": [5000]
}

import pandas as pd
df = pd.DataFrame(data)

map1 = folium.Map(
    location=[27.1, 85.1],
    zoom_start=10
)

folium.Choropleth(
    geo_data=geo_data,
    data=df,
    columns=["Area", "Population"],
    key_on="feature.properties.name",
    fill_color="YlOrRd",
    legend_name="Population"
).add_to(map1)

map1.save("choropleth_map.html")