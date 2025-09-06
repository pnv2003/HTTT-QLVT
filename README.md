# HeThongQuanLiVanTai (Transport Management System)

Hệ thống quản lý vận tải với giao diện hoàn toàn bằng tiếng Việt.

## Công nghệ sử dụng
- **Frontend**: Streamlit
- **Backend**: FastAPI
- **Database**: SQLite
- **Language**: Python

## Cấu trúc dự án
```
web/
├── backend/           # FastAPI backend
├── frontend/          # Streamlit frontend
├── database/          # Database models and scripts
├── requirements.txt   # Dependencies
└── README.md         # This file
```

## Cài đặt và chạy

1. Cài đặt dependencies:
```bash
pip install -r requirements.txt
```

2. Khởi tạo database:
```bash
python database/init_db.py
```

3. Chạy backend (FastAPI):
```bash
uvicorn backend.main:app --reload --port 8000
```

4. Chạy frontend (Streamlit):
```bash
streamlit run frontend/main.py
```

## Chức năng

### Quản lý khách hàng
- Mã khách hàng, Tên, Mã số thuế, Email, Số điện thoại, Địa chỉ, Ngày tạo

### Quản lý tài xế  
- Mã tài xế, Họ tên, Số điện thoại, Số bằng lái, Trạng thái, Ngày tạo

### Quản lý xe
- **Đầu kéo**: Mã đầu kéo, Biển số, Trạng thái, Ngày tạo, Hành động
- **Rơ mooc**: Mã rơ mooc, Biển số, Trạng thái, Hành động

### Quản lý đơn hàng
- Mã Booking, Loại Booking, Khách hàng, Số lượng container, Loại container, Container khô/lạnh, Địa điểm nhận, Địa điểm giao, Ngày vận chuyển, Giờ closing, Trạng thái

### Điều phối
- Chọn tài xế, đầu kéo, rơ mooc và đơn hàng tương ứng

### Quản lý chuyến
- Mã chuyến, Ngày bắt đầu, Ngày kết thúc, Tài xế, Đầu kéo, Rơ mooc, Trạng thái
