# ImageProcessing MVP

Xử lý ảnh UAV (orthophoto từ WebODM): phân tích thực vật bằng ExG, phát hiện xe bằng YOLO11 OBB, hiển thị trên WebMap (Leaflet + TiTiler).

## Cần có

- Windows, [Python 3.13](https://www.python.org/downloads/), [Git](https://git-scm.com/)
- Mạng Internet (để cài thư viện, tải model và hiện bản đồ nền)

## Cài đặt (làm một lần)

Mở PowerShell:

```powershell
git clone https://github.com/tanxuanthien2k6-sys/ImageProcessing_MVP.git
cd ImageProcessing_MVP
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Nếu PowerShell chặn lệnh `Activate.ps1`, chạy lệnh sau rồi kích hoạt lại:

```powershell
Set-ExecutionPolicy -Scope Process RemoteSigned
```

Ảnh đầu vào phải nằm ở `data\geotiff\Brighton-Beach-Road-6-23-2016-orthophoto.tif`. Nếu chưa có, hãy xin file này và chép vào đúng thư mục.

## Xử lý ảnh (làm một lần)

```powershell
python vegetation.py
```

Đóng cửa sổ hiện mask để chương trình chạy tiếp. Sau đó:

```powershell
python detect.py
python -c "from rasterio.shutil import copy; copy('data/geotiff/Brighton-Beach-Road-6-23-2016-orthophoto.tif', 'data/processed/ortho_cog.tif', driver='COG')"
```

## Mở bản đồ

```powershell
py run.py
```

Trình duyệt tự mở `http://127.0.0.1:8080/map.html`. Nếu báo lỗi vì máy chủ khởi động chậm, nhấn `F5`. Nhấn `Enter` trong PowerShell để tắt.

Lần sau chỉ cần vào thư mục dự án và chạy `py run.py`.

## Kết quả

| File | Nội dung |
|---|---|
| `results/vegetation_mask.png` | Vùng thực vật |
| `results/vehicles.png` | Xe được phát hiện |
| `results/vehicles.geojson` | Vị trí xe theo tọa độ địa lý |

## Lỗi thường gặp

- **Không thấy ảnh trên bản đồ:** kiểm tra đã tạo `data/processed/ortho_cog.tif` và `veg_cog.tif`.
- **Cổng 8000 hoặc 8080 đang bị dùng:** tắt cửa sổ máy chủ cũ rồi chạy lại.
- **Bản đồ nền báo 403:** mở qua địa chỉ `127.0.0.1`, không nhấp đúp vào `map.html`.

## Hạn chế

- ExG chỉ dùng ảnh RGB, không phải NDVI, và không phân biệt cỏ với cây.
- YOLO dùng model có sẵn, chưa huấn luyện thêm, nên có thể bỏ sót hoặc nhận nhầm.
- Ảnh mẫu là khu Brighton Beach. Đổi ảnh khác thì cần sửa đường dẫn trong `vegetation.py`, `detect.py` và lệnh tạo COG.
