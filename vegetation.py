import os
import numpy as np
import rasterio
import matplotlib.pyplot as plt

path = "data/geotiff/Brighton-Beach-Road-6-23-2016-orthophoto.tif"

with rasterio.open(path) as src:
    r, g, b = src.read([1, 2, 3]).astype("float32")
    valid = src.dataset_mask() > 0

total = r + g + b
total[total == 0] = 1
exg = (2 * g - r - b) / total
veg = (exg > 0.08) & valid

print(f"Thuc vat: {veg.sum() / valid.sum() * 100:.1f}% dien tich anh")

os.makedirs("results", exist_ok=True)
plt.imsave("results/vegetation_mask.png", veg, cmap="gray")

plt.figure(figsize=(12, 8))
plt.imshow(veg, cmap="Greens")
plt.title("Vegetation mask (ExG)")
plt.axis("off")
plt.show()

from rasterio.shutil import copy

with rasterio.open(path) as src:
    crs, transform = src.crs, src.transform

rgba = np.zeros((4, *veg.shape), dtype="uint8")
rgba[0][veg] = 255          # mau vang
rgba[1][veg] = 220
rgba[3][veg] = 120          # do trong suot

os.makedirs("data/processed", exist_ok=True)
with rasterio.open("data/processed/veg_tmp.tif", "w", driver="GTiff",
                   height=veg.shape[0], width=veg.shape[1], count=4,
                   dtype="uint8", crs=crs, transform=transform,
                   photometric="RGB", alpha="YES") as dst:
    dst.write(rgba)

copy("data/processed/veg_tmp.tif", "data/processed/veg_cog.tif", driver="COG")
print("Da tao veg_cog.tif")