import folium

map1 = folium.Map(
    location=[27.7172, 85.3240],
    zoom_start=12
)

folium.Marker(
    [27.7172, 85.3240],
    popup="Kathmandu"
).add_to(map1)

folium.Marker(
    [28.2096, 83.9856],
    popup="Pokhara"
).add_to(map1)

map1.save("nepal_markers.html")