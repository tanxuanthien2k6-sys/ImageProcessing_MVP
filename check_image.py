import rasterio
import matplotlib.pyplot as plt

path = "data/geotiff/Brighton-Beach-Road-6-23-2016-orthophoto.tif"

with rasterio.open(path) as src:
    image = src.read([1, 2, 3])
    image = image.transpose(1, 2, 0)

plt.figure(figsize=(12, 8))
plt.imshow(image)
plt.title("WebODM Orthophoto")
plt.axis("off")
plt.show()
