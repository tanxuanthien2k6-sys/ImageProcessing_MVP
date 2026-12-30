import os
import cv2
import numpy as np
import rasterio
from ultralytics import YOLO

path = "data/geotiff/Brighton-Beach-Road-6-23-2016-orthophoto.tif"
with rasterio.open(path) as src:
    img = src.read([3, 2, 1]).transpose(1, 2, 0)  # BGR
img = np.ascontiguousarray(img)

model = YOLO("yolo11m-obb.pt")
TILE, STEP = 1024, 768
boxes, scores = [], []

for scale in [0.35, 0.5, 0.75]:
    small = cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    h, w = small.shape[:2]
    for y in range(0, max(h - TILE, 0) + STEP, STEP):
        for x in range(0, max(w - TILE, 0) + STEP, STEP):
            res = model(small[y:y+TILE, x:x+TILE], imgsz=TILE, conf=0.1, verbose=False)[0]
            for xyxy, conf, cls in zip(res.obb.xyxy.tolist(), res.obb.conf.tolist(), res.obb.cls.tolist()):
                if "vehicle" in model.names[int(cls)]:
                    x1, y1, x2, y2 = xyxy
                    boxes.append([int((x1 + x) / scale), int((y1 + y) / scale),
                                  int((x2 - x1) / scale), int((y2 - y1) / scale)])
                    scores.append(conf)

keep = np.array(cv2.dnn.NMSBoxes(boxes, scores, 0.1, 0.4)).flatten() if boxes else []
for i in keep:
    x, y, bw, bh = boxes[i]
    cv2.rectangle(img, (x, y), (x + bw, y + bh), (0, 0, 255), 8)
    cv2.putText(img, f"{scores[i]:.2f}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

os.makedirs("results", exist_ok=True)
cv2.imwrite("results/vehicles.png", img)
print("So xe phat hien:", len(keep))

import json
from rasterio.warp import transform

features = []
with rasterio.open(path) as src:
    for i in keep:
        x, y, bw, bh = boxes[i]
        corners = [(x, y), (x + bw, y), (x + bw, y + bh), (x, y + bh), (x, y)]
        pts = [src.transform * c for c in corners]
        lon, lat = transform(src.crs, "EPSG:4326", [p[0] for p in pts], [p[1] for p in pts])
        features.append({
            "type": "Feature",
            "properties": {"confidence": round(scores[i], 2)},
            "geometry": {"type": "Polygon", "coordinates": [list(zip(lon, lat))]}
        })

with open("results/vehicles.geojson", "w") as f:
    json.dump({"type": "FeatureCollection", "features": features}, f)
print("Da luu results/vehicles.geojson")