from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# ===== KHÁCH HÀNG SCHEMAS =====
class KhachHangBase(BaseModel):
    ten: str
    ma_so_thue: Optional[str] = None
    email: Optional[str] = None
    so_dien_thoai: Optional[str] = None
    dia_chi: Optional[str] = None

class KhachHangCreate(KhachHangBase):
    ma_khach_hang: str

class KhachHangUpdate(KhachHangBase):
    ten: Optional[str] = None

class KhachHangResponse(KhachHangBase):
    ma_khach_hang: str
    ngay_tao: datetime

    class Config:
        from_attributes = True

# ===== TÀI XẾ SCHEMAS =====
class TaiXeBase(BaseModel):
    ho_ten: str
    so_dien_thoai: Optional[str] = None
    so_bang_lai: Optional[str] = None
    trang_thai: Optional[str] = "Sẵn sàng"

class TaiXeCreate(TaiXeBase):
    ma_tai_xe: str

class TaiXeUpdate(TaiXeBase):
    ho_ten: Optional[str] = None

class TaiXeResponse(TaiXeBase):
    ma_tai_xe: str
    ngay_tao: datetime

    class Config:
        from_attributes = True

# ===== ĐẦU KÉO SCHEMAS =====
class DauKeoBase(BaseModel):
    bien_so: str
    trang_thai: Optional[str] = "Sẵn sàng"

class DauKeoCreate(DauKeoBase):
    ma_dau_keo: str

class DauKeoUpdate(DauKeoBase):
    bien_so: Optional[str] = None

class DauKeoResponse(DauKeoBase):
    ma_dau_keo: str
    ngay_tao: datetime

    class Config:
        from_attributes = True

# ===== RƠ MOOC SCHEMAS =====
class RoMoocBase(BaseModel):
    bien_so: str
    trang_thai: Optional[str] = "Sẵn sàng"

class RoMoocCreate(RoMoocBase):
    ma_ro_mooc: str

class RoMoocUpdate(RoMoocBase):
    bien_so: Optional[str] = None

class RoMoocResponse(RoMoocBase):
    ma_ro_mooc: str
    ngay_tao: datetime

    class Config:
        from_attributes = True

# ===== ĐƠN HÀNG SCHEMAS =====
class DonHangBase(BaseModel):
    loai_booking: Optional[str] = None
    ma_khach_hang: str
    so_luong_container: Optional[int] = None
    loai_container: Optional[str] = None
    container_kho_lanh: Optional[str] = None
    dia_diem_nhan: Optional[str] = None
    dia_diem_giao: Optional[str] = None
    ngay_van_chuyen: Optional[datetime] = None
    gio_closing: Optional[str] = None
    trang_thai: Optional[str] = "Chờ xử lý"

class DonHangCreate(DonHangBase):
    ma_booking: str

class DonHangUpdate(DonHangBase):
    ma_khach_hang: Optional[str] = None

class DonHangResponse(DonHangBase):
    ma_booking: str
    ngay_tao: datetime

    class Config:
        from_attributes = True

# ===== CHUYẾN XE SCHEMAS =====
class ChuyenXeBase(BaseModel):
    ngay_bat_dau: Optional[datetime] = None
    ngay_ket_thuc: Optional[datetime] = None
    ma_tai_xe: str
    ma_dau_keo: str
    ma_ro_mooc: str
    ma_booking: str
    trang_thai: Optional[str] = "Đang chuẩn bị"

class ChuyenXeCreate(ChuyenXeBase):
    ma_chuyen: str

class ChuyenXeUpdate(ChuyenXeBase):
    ma_tai_xe: Optional[str] = None
    ma_dau_keo: Optional[str] = None
    ma_ro_mooc: Optional[str] = None
    ma_booking: Optional[str] = None

class ChuyenXeResponse(ChuyenXeBase):
    ma_chuyen: str
    ngay_tao: datetime

    class Config:
        from_attributes = True
