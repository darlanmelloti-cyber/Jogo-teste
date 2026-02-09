import folium

# Create a map centered around Betim, MG
betim_map = folium.Map(location=[-20.0155, -44.1989], zoom_start=12)

# Add markers for significant locations
locations = {
    'Centro': [-20.0155, -44.1989],
    'Shopping Partage Betim': [-20.0185, -44.2068],
    'Praça da Assembleia': [-20.0214, -44.2084],
    'Betim City Hall': [-20.0200, -44.1980]
}

for location, coordinates in locations.items():
    folium.Marker(location=coordinates, popup=location).add_to(betim_map)

# Save the map to an HTML file
betim_map.save('map.html')
