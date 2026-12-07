import csv
import pandas as pd
from shapely.geometry import Point, Polygon
import geopandas as gpd
import numpy as np
import folium
import datetime
import glob
import os
import sys

# Configure paths (Change path to your local directory containing Danish AIS CSV files)
path = 'data/dk_csv_jan2018/'
all_files = glob.glob(os.path.join(path, "*.csv"))

li = []
for filename in all_files:
    # Read specified columns from all files in chunks to optimize memory usage
    chunks = pd.read_csv(filename, chunksize=100000, usecols=[0, 3, 4, 7, 10, 13, 15, 16])
    data = pd.concat(chunks)
    li.append(data)

if li:
    aisdk = pd.concat(li, axis=0, ignore_index=True)
    aisdk.columns = aisdk.columns.str.strip().str.lower().str.replace(' ', '')
    
    # Filter cargo ships and speed under 2 knots
    aisdk = aisdk.query('shiptype == "Cargo"')
    aisdk = aisdk.query('sog <= 2')
    
    # Create geographical points
    geometry = [Point(xy) for xy in zip(aisdk['longitude'], aisdk['latitude'])]
    crs = 'EPSG:4326'
    aisdk = gpd.GeoDataFrame(aisdk, crs=crs, geometry=geometry)
    
    # Parse timestamp
    aisdk['timestamp'] = pd.to_datetime(aisdk['# timestamp'], dayfirst=True, errors='coerce')
    aisdk = aisdk.iloc[:, [3, 4, 6, 7, 8, 9]]
    aisdk = aisdk.reset_index(drop=True)
    
    # Create a bounding polygon representing Aarhus Port
    latpointlist = [56.1829, 56.17475814797168, 56.154464520957134, 56.127734607990774, 56.11286274460217, 56.1343, 56.1518, 56.1726]
    lonpointlist = [10.2373, 10.295585359913417, 10.301649142399857, 10.268521195340858, 10.233436300061047, 10.2101, 10.2149, 10.2271]
    polygon_geom = Polygon(zip(lonpointlist, latpointlist))
    
    aarhus_polygon = gpd.GeoDataFrame(index=[0], crs=crs, geometry=[polygon_geom])
    
    # Filter ships inside the polygon boundary
    ais_aarhus = []
    polygon_geometry = aarhus_polygon.loc[0, 'geometry']
    for i in range(len(aisdk)):
        if aisdk.geometry[i].within(polygon_geometry):
            ais_aarhus.append(aisdk.iloc[i])
            
    if ais_aarhus:
        ais_aarhus_df = pd.DataFrame(ais_aarhus)
        ais_aarhus_df.to_csv('jan_2018_31.csv', index=False)
        print("Preprocessing successfully completed!")
else:
    print("No source files found. Please place your AIS CSV dataset inside the configured data directory.")
