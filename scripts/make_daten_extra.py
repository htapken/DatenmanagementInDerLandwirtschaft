"""Erzeugt zusaetzliche Uebungs-/Beispieldaten in daten/ (synthetisch): proben.csv, dgm10.tif, schlaege.csv, gewaesser.csv, boden.csv, ndvi_schlag1.csv"""
import os, numpy as np, pandas as pd, geopandas as gpd, rasterio
from rasterio.transform import from_origin
from rasterio.mask import mask
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = f'{ROOT}/daten'
s = gpd.read_file(f'{D}/hof_hasetal.gpkg', layer='schlaege'); b = gpd.read_file(f'{D}/boden.gpkg'); g = gpd.read_file(f'{D}/gewaesser.gpkg')
# WKT-Dateien (fuer Java-Beispiele ohne GeoPackage-Treiber)
pd.DataFrame({'schlag_id': s.schlag_id, 'bezeichnung': s.bezeichnung, 'kultur_2026': s.kultur_2026, 'wkt': s.geometry.to_wkt(rounding_precision=2)}).to_csv(f'{D}/schlaege.csv', index=False)
pd.DataFrame({'name': g.name, 'wkt': g.geometry.to_wkt(rounding_precision=2)}).to_csv(f'{D}/gewaesser.csv', index=False)
pd.DataFrame({'bodenart': b.bodenart, 'wkt': b.geometry.to_wkt(rounding_precision=2)}).to_csv(f'{D}/boden.csv', index=False)
# Bodenproben: 60 Punkte im Hofbereich
rng = np.random.default_rng(42); X0, Y0 = 434900, 5794000
pr = pd.DataFrame({'probe_id': range(1, 61), 'x': (X0 + rng.uniform(60, 1640, 60)).round(1), 'y': (Y0 + rng.uniform(20, 1630, 60)).round(1)})
pr.to_csv(f'{D}/proben.csv', index=False)
# Digitales Hoehenmodell 10 m (synthetisch): sanfte Neigung nach Nordosten plus Huegel
H, W = 165, 170; yy, xx = np.mgrid[0:H, 0:W]
z = 52 + 0.045 * xx + 0.035 * yy + 4 * np.exp(-(((xx - 120) / 30) ** 2 + ((yy - 70) / 25) ** 2)) + rng.normal(0, .15, (H, W))
prof = dict(driver='GTiff', height=H, width=W, count=1, dtype='float32', crs='EPSG:25832', transform=from_origin(X0, Y0 + H * 10, 10, 10), nodata=-9999)
with rasterio.open(f'{D}/dgm10.tif', 'w', **prof) as dst: dst.write(z.astype('float32'), 1)
# NDVI-Zeitreihe Schlag 1 aus den Szenen
idx = pd.read_csv(f'{D}/szenen/index.csv'); rows = []
for r in idx.itertuples():
    with rasterio.open(f'{D}/szenen/s2_{r.datum.replace("-", "")}.tif') as src:
        arr, _ = mask(src, [s.geometry.iloc[0]], crop=True, filled=False)
        red, nir = arr[0].astype('float32'), arr[1].astype('float32')
        sc = 10000.0 if nir.max() > 2 else 1.0
        nd = ((nir - red) / (nir + red + 1e-9)).compressed() if hasattr(((nir - red)), 'compressed') else ((nir - red) / (nir + red + 1e-9)).ravel()
        rows.append({'datum': r.datum, 'ndvi_mittel': round(float(np.mean(nd)), 3), 'wolke': int(r.wolke)})
pd.DataFrame(rows).to_csv(f'{D}/ndvi_schlag1.csv', index=False)
print('ok')
