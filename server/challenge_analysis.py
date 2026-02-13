import geopandas as gpd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

# Database connection parameters
host = "localhost"
port = "5432"
dbname = "gme221"
user = "mynha"
password = "P@ssw0rd"
password_encoded = quote_plus(password)

conn_str = f"postgresql+psycopg2://{user}:{password_encoded}@{host}:{port}/{dbname}"
engine = create_engine(conn_str)

# Load data from PostGIS
sql_parcel = "SELECT parcel_pin, geom FROM public.parcel"
sql_landuse = "SELECT name, geom FROM public.landuse"

parcels = gpd.read_postgis(sql_parcel, engine, geom_col="geom")
landuse = gpd.read_postgis(sql_landuse, engine, geom_col="geom")

# Reproject to EPSG:3395 for accurate area calculations
parcels = parcels.to_crs(epsg=3395)
landuse = landuse.to_crs(epsg=3395)

# Calculate total parcel area
parcels["total_area"] = parcels.geometry.area

# Perform spatial overlay
overlay = gpd.overlay(parcels, landuse, how="intersection")
overlay["landuse_area"] = overlay.geometry.area

# Calculate percentage
overlay["percentage"] = ((overlay["landuse_area"] / overlay["total_area"]) * 100).round(2)

# Filter for non-residential landuse with ≥50% coverage
non_residential = overlay[
    ((overlay["name"] != "Residential Zone - Low Density") &
     (overlay["name"] != "Residential Zone - Medium Density")) &
    (overlay["percentage"] >= 50)
].copy()

print(f"Found {len(non_residential)} non-residential dominant parcels")
print(non_residential.head())

# Reproject to EPSG:4326 for GeoJSON export
non_residential = non_residential.to_crs(epsg=4326)
non_residential.to_file("output/challenge_result.geojson", driver="GeoJSON")
print("Challenge GeoJSON saved successfully.")
