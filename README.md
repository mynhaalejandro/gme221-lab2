# GmE 221 – Laboratory Exercise 2
## Overview
This laboratory performs a parcel–landuse overlay analysis using Python
(GeoPandas).
Spatial data are retrieved from PostGIS using minimal SQL.
Overlay, area computation, percentage calculation, and classification are
executed in Python.
The final output is exported as a GeoJSON file for visualization in QGIS.
---
## Environment Setup
- Python 3.x
- PostgreSQL with PostGIS
- GeoPandas, SQLAlchemy, psycopg2
---
## How to Run
1. Activate the virtual environment
2. Run `analysis.py` to execute the overlay and classification
3. Load the generated GeoJSON file in QGIS
---
## Outputs
- GeoJSON file: `output/dominant_residential.geojson`
- Visualization in QGIS


---
## Reflection on GIS IO Transformation

**What is the difference between storing geometry in PostGIS and representing it in GeoPandas?**

PostGIS stores geometry as binary spatial data types in a relational database that is optimized for persistent storage and spatial indexing. GeoPandas represents geometry as in-memory Python objects (geometries) within a DataFrame structure that is designed for manipulation and analysis. The database format is for storage while the Python representation is for computation and printing.

**Why is this step considered Input (IO) rather than analysis?**

This step only retrieves and loads existing data from one format (database) into another (Python objects). No spatial operations, transformations or computations are performed on the geometry or attributes. It is purely data that is is transferring information from storage into working memory without altering its spatial or attribute properties.

**How does this relate to the "Input / Process / Output" structure of GIS algorithms discussed in Lecture 3?**

This represents the Input phase: data is read from its storage format (PostGIS) and converted into a computational representation (GeoDataFrames). The Process phase will perform spatial overlay and classification operations on these data structures. The Output phase will export results to GeoJSON. This separation ensures that storage format, processing logic and the output format will remain independent.

---
## Reflection on Spatial Overlay and Classification Process

The CRS transformation is necessary because geographic CRS (EPSG:4326) uses angular units that cannot accurately measure planar area while projected CRS (EPSG:3395) uses linear units that enables accurate calculations. On the other hand, the projection choice affects accuracy that means that an optimized projection minimizes distortion while inappropriate projections can significantly misestimate areas at different latitudes. The overlay operation creates new spatial units by intersecting parcel and landuse geometries that produces polygon fragments that combine attributes from both layers and did not previously exist as discrete entities. The classification is analytical because it transforms raw measurements into meaningful categories based on logical criteria (>=60% threshold), this is one way in interpreting data to answer spatial questions. The classification is sensitive to topology errors since sliver polygons produce misleading percentages and small errors create false fragments that affects dominance near threshold boundaries. Changing the threshold alters spatial patterns: lower thresholds (50%) expand classified extent while higher thresholds (70%) restrict it and this directly controls output patterns.


---
## Challenge Analysis Reflection

**What spatial question did you choose?**

I chose to identify parcels where non-residential landuse occupies >=50% of the parcel area (Option 1 - Dominant Non-Residential Parcels).

**What algorithmic steps did you design?**

1. Load parcel and landuse data from PostGIS
2. Reproject to EPSG:3395 for accurate area calculations
3. Calculate total parcel area
4. Perform spatial overlay (intersection) between parcels and landuse
5. Calculate landuse area and percentage for each fragment
6. Filter for non-residential zones (excluding low and medium density residential) with >=50% coverage
7. Reproject to EPSG:4326 and export as GeoJSON

**How does your logic differ from the guided example?**

The guided example filtered for residential zones with >=60% threshold while my analysis filters for non-residential zones (by excluding residential categories) with a >=50% threshold. The core spatial operations remain the same but the classification criteria are inverted and the threshold is lowered to capture a broader set of dominant non-residential parcels.
