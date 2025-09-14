from geopy.geocoders import Nominatim
import folium
import osmnx as ox
from shapely.ops import unary_union
from shapely.geometry import Point, Polygon
print(ox.__version__)


geolocator = Nominatim(user_agent="my_app")
location = geolocator.geocode("מנחת שלמה , פתח תקווה, ישראל")
print(location)
if location:
    print("Address:", location.address)
    print("Latitude:", location.latitude)
    print("Longitude:", location.longitude)
    print("Raw data:", location.raw) # Provides more detailed information
else:
    print("Location not found.")

coordinates = location.latitude, location.longitude # Latitude, Longitude
location = geolocator.reverse(coordinates)

if location:
    print("Address:", location.address)
    print("Latitude:", location.latitude)
    print("Longitude:", location.longitude)
    print("Raw data:", location.raw)
else:
    print("Address not found for these coordinates.")


point = Point(location.longitude, location.latitude)

# buffer קטן סביב הנקודה
buffer = point.buffer(0.0005)

# שליפת בניינים מהאזור
tags = {"building": True}
gdf = ox.features.features_from_polygon(buffer, tags=tags)

# בחירת הבניין הקרוב ביותר לנקודה
gdf["distance"] = gdf.geometry.centroid.distance(point)
building = gdf.loc[gdf["distance"].idxmin()]

# יצירת מפה במרכז הבניין
m = folium.Map(location=[location.latitude, location.longitude], zoom_start=18)

# הוספת הפוליגון עם צבע
folium.GeoJson(
    building.geometry.__geo_interface__,
    style_function=lambda x: {
        "fillColor": "red",
        "color": "black",
        "weight": 0,
        "fillOpacity": 1,
    }
).add_to(m)

m.save("building.html")

# שמירת המפה כ־HTML
m.save("map_osm_buildings.html")
print("המפה נשמרה כ-map_osm_buildings.html. פתח בדפדפן כדי לראות את הבניינים.")

# אזור לחיפוש (תל אביב)
place = "Tel Aviv, Israel"

# שליפת כל הרחובות באזור
tags = {"highway": True}
gdf = ox.features.features_from_place(place, tags=tags)

# בחירת רחוב מסוים לפי שם (לדוגמה "אלנבי")
street = gdf[gdf["name"] == "אלנבי"].iloc[0]

# יצירת מפה סביב הרחוב
lat, lon = street.geometry.centroid.y, street.geometry.centroid.x
m = folium.Map(location=[lat, lon], zoom_start=16)

# הוספת הרחוב בצבע כחול
folium.GeoJson(
    street.geometry.__geo_interface__,
    style_function=lambda x: {
        "color": "red",
        "weight": 5,
    }
).add_to(m)

m.save("street.html")

# שם העיר
city_name = "Tel Aviv, Israel"

# קבלת הפוליגון של העיר
gdf = ox.geocode_to_gdf(city_name)  # GeoDataFrame עם גבולות העיר

# יצירת מפה סביב מרכז העיר
lat, lon = gdf.geometry.centroid.y.values[0], gdf.geometry.centroid.x.values[0]
m = folium.Map(location=[lat, lon], zoom_start=12)

# צביעת גבולות העיר
folium.GeoJson(
    gdf.geometry.__geo_interface__,
    style_function=lambda x: {
        "fillColor": "green",
        "color": "black",
        "weight": 2,
        "fillOpacity": 0.3,
    }
).add_to(m)

m.save("city.html")

# אזור חיפוש
place = "Bnei Brak, Israel"

# שליפת כל הרחובות והבניינים
gdf_streets = ox.features.features_from_place(place, tags={"highway": True})
gdf_buildings = ox.features.features_from_place(place, tags={"building": True})


# בחירת כל הקטעים של הרחוב לפי שם
street_name = "רבי עקיבא"
street_segments = gdf_streets[gdf_streets["name"] == street_name]

# איחוד כל הקטעים של הרחוב
street_merged = unary_union(street_segments.geometry)

# buffer סביב הרחוב המאוחד (~50 מטר)
street_buffer = street_merged.buffer(0.0002)

# שליפת כל הבניינים בתוך ה-buffer
buildings_near_street = gdf_buildings[gdf_buildings.geometry.intersects(street_buffer)]

# איחוד הרחוב + כל הבניינים לפוליגון אחד
all_geoms = [street_merged] + list(buildings_near_street.geometry)
merged = unary_union(all_geoms)

# יצירת מפה סביב הרחוב
lat, lon = street_segments.geometry.centroid.y.mean(), street_segments.geometry.centroid.x.mean()
m = folium.Map(location=[lat, lon], zoom_start=16)

# ציור הפוליגון המלא
folium.GeoJson(
    merged.__geo_interface__,
    style_function=lambda x: {
        "fillColor": "green",
        "color": "green",
        "weight": 0,
        "fillOpacity": 0.4
    }
).add_to(m)

m.save("full_street_with_buildings.html")
