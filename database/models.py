from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime

Base = declarative_base()

# Bảng Khách hàng
class KhachHang(Base):
    __tablename__ = "khach_hang"
    
    ma_khach_hang = Column(String(20), primary_key=True)
    ten = Column(String(255), nullable=False)
    ma_so_thue = Column(String(20))
    email = Column(String(100))
    so_dien_thoai = Column(String(15))
    dia_chi = Column(Text)
    ngay_tao = Column(DateTime, default=datetime.now)
    
    # Relationship
    don_hangs = relationship("DonHang", back_populates="khach_hang")

# Bảng Tài xế
class TaiXe(Base):
    __tablename__ = "tai_xe"
    
    ma_tai_xe = Column(String(20), primary_key=True)
    ho_ten = Column(String(255), nullable=False)
    so_dien_thoai = Column(String(15))
    so_bang_lai = Column(String(20))
    trang_thai = Column(String(20), default="Sẵn sàng")  # Sẵn sàng, Bận, Nghỉ
    ngay_tao = Column(DateTime, default=datetime.now)
    
    # Relationship
    chuyen_xe = relationship("ChuyenXe", back_populates="tai_xe")

# Bảng Đầu kéo
class DauKeo(Base):
    __tablename__ = "dau_keo"
    
    ma_dau_keo = Column(String(20), primary_key=True)
    bien_so = Column(String(20), nullable=False)
    trang_thai = Column(String(20), default="Sẵn sàng")  # Sẵn sàng, Đang chạy, Bảo trì
    ngay_tao = Column(DateTime, default=datetime.now)
    
    # Relationship
    chuyen_xe = relationship("ChuyenXe", back_populates="dau_keo")

# Bảng Rơ mooc
class RoMooc(Base):
    __tablename__ = "ro_mooc"
    
    ma_ro_mooc = Column(String(20), primary_key=True)
    bien_so = Column(String(20), nullable=False)
    trang_thai = Column(String(20), default="Sẵn sàng")  # Sẵn sàng, Đang chạy, Bảo trì
    ngay_tao = Column(DateTime, default=datetime.now)
    
    # Relationship
    chuyen_xe = relationship("ChuyenXe", back_populates="ro_mooc")

# Bảng Đơn hàng
class DonHang(Base):
    __tablename__ = "don_hang"
    
    ma_booking = Column(String(20), primary_key=True)
    loai_booking = Column(String(50))
    ma_khach_hang = Column(String(20), ForeignKey("khach_hang.ma_khach_hang"))
    so_luong_container = Column(Integer)
    loai_container = Column(String(20))  # 20ft, 40ft, 45ft
    container_kho_lanh = Column(String(10))  # Khô, Lạnh
    dia_diem_nhan = Column(String(255))
    dia_diem_giao = Column(String(255))
    ngay_van_chuyen = Column(DateTime)
    gio_closing = Column(String(10))
    trang_thai = Column(String(20), default="Chờ xử lý")  # Chờ xử lý, Đã giao, Đang vận chuyển
    ngay_tao = Column(DateTime, default=datetime.now)
    
    # Relationship
    khach_hang = relationship("KhachHang", back_populates="don_hangs")
    chuyen_xe = relationship("ChuyenXe", back_populates="don_hang")

# Bảng Chuyến xe
class ChuyenXe(Base):
    __tablename__ = "chuyen_xe"
    
    ma_chuyen = Column(String(20), primary_key=True)
    ngay_bat_dau = Column(DateTime)
    ngay_ket_thuc = Column(DateTime)
    ma_tai_xe = Column(String(20), ForeignKey("tai_xe.ma_tai_xe"))
    ma_dau_keo = Column(String(20), ForeignKey("dau_keo.ma_dau_keo"))
    ma_ro_mooc = Column(String(20), ForeignKey("ro_mooc.ma_ro_mooc"))
    ma_booking = Column(String(20), ForeignKey("don_hang.ma_booking"))
    trang_thai = Column(String(20), default="Đang chuẩn bị")  # Đang chuẩn bị, Đang chạy, Hoàn thành
    ngay_tao = Column(DateTime, default=datetime.now)
    
    # Relationships
    tai_xe = relationship("TaiXe", back_populates="chuyen_xe")
    dau_keo = relationship("DauKeo", back_populates="chuyen_xe")
    ro_mooc = relationship("RoMooc", back_populates="chuyen_xe")
    don_hang = relationship("DonHang", back_populates="chuyen_xe")

# Database engine and session
DATABASE_URL = "sqlite:///./transport_management.db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
