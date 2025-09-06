# Hướng dẫn Cài đặt và Sử dụng

## 📋 Yêu cầu hệ thống
- Python 3.8 trở lên
- Git (tùy chọn)

## 🚀 Cài đặt

### Bước 1: Clone hoặc tải xuống dự án
```bash
git clone <repository-url>
cd web
```

### Bước 2: Tạo và kích hoạt Virtual Environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux/Mac  
source .venv/bin/activate
```

### Bước 3: Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### Bước 4: Khởi tạo database
```bash
python database/init_db.py
```

## 🏃‍♂️ Chạy ứng dụng

### Cách 1: Sử dụng VS Code Tasks (Khuyến nghị)
1. Mở dự án trong VS Code
2. Nhấn `Ctrl+Shift+P` -> `Tasks: Run Task`
3. Chọn:
   - **"Khởi tạo Database"** (chỉ chạy lần đầu)
   - **"Chạy Backend (FastAPI)"**  
   - **"Chạy Frontend (Streamlit)"**

### Cách 2: Chạy thủ công

**Terminal 1 - Backend:**
```bash
cd web
uvicorn backend.main:app --reload --port 8000
```

**Terminal 2 - Frontend:** 
```bash  
cd web
streamlit run frontend/main.py
```

## 🌐 Truy cập ứng dụng

- **Frontend (Streamlit)**: http://localhost:8501
- **Backend API (FastAPI)**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## 📊 Cấu trúc Database

### Bảng chính:
1. **khach_hang** - Quản lý khách hàng
2. **tai_xe** - Quản lý tài xế  
3. **dau_keo** - Quản lý đầu kéo
4. **ro_mooc** - Quản lý rơ mooc
5. **don_hang** - Quản lý đơn hàng
6. **chuyen_xe** - Quản lý chuyến xe

### Dữ liệu mẫu có sẵn:
- 2 khách hàng
- 2 tài xế
- 2 đầu kéo  
- 2 rơ mooc

## 🔧 Chức năng chính

### 1. 👥 Quản lý Khách hàng
- Thêm, sửa, xóa khách hàng
- Các trường: Mã khách hàng, Tên, Mã số thuế, Email, SĐT, Địa chỉ

### 2. 🚗 Quản lý Tài xế
- Thêm, sửa, xóa tài xế
- Các trường: Mã tài xế, Họ tên, SĐT, Số bằng lái, Trạng thái

### 3. 🚚 Quản lý Xe
- **Đầu kéo**: Mã đầu kéo, Biển số, Trạng thái
- **Rơ mooc**: Mã rơ mooc, Biển số, Trạng thái

### 4. 📦 Quản lý Đơn hàng
- Tạo đơn booking với đầy đủ thông tin
- Các loại container: 20ft, 40ft, 45ft
- Container khô/lạnh

### 5. 🎯 Điều phối
- Ghép tài xế, xe và đơn hàng thành chuyến
- Chỉ ghép được tài nguyên "Sẵn sàng"

### 6. 🛣️ Quản lý Chuyến
- Xem danh sách tất cả chuyến xe
- Cập nhật trạng thái chuyến
- Xóa chuyến xe

## 🐛 Troubleshooting

### Lỗi kết nối API
- Đảm bảo Backend đang chạy trên port 8000
- Kiểm tra firewall có chặn không

### Lỗi Database
- Chạy lại `python database/init_db.py`
- Xóa file `transport_management.db` và tạo lại

### Lỗi Dependencies
- Cập nhật pip: `python -m pip install --upgrade pip`
- Cài đặt lại: `pip install -r requirements.txt --force-reinstall`

## 📝 Ghi chú

- Tất cả giao diện đều bằng tiếng Việt
- Database sử dụng SQLite, file lưu tại `transport_management.db`
- API tự động tạo documentation tại `/docs`
- Frontend tự động refresh khi có thay đổi dữ liệu

## 🔄 Phát triển tiếp

Để thêm chức năng mới:
1. Cập nhật model trong `database/models.py`
2. Tạo schema trong `backend/schemas.py`  
3. Thêm API endpoint trong `backend/main.py`
4. Cập nhật UI trong `frontend/main.py`
