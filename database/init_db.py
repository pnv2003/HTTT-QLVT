from models import Base, engine, SessionLocal
from models import KhachHang, TaiXe, DauKeo, RoMooc, DonHang, ChuyenXe
from datetime import datetime

def init_database():
    """Tạo tất cả bảng trong database"""
    Base.metadata.create_all(bind=engine)
    print("✅ Database đã được khởi tạo thành công!")

def seed_sample_data():
    """Thêm dữ liệu mẫu"""
    db = SessionLocal()
    
    try:
        # Thêm khách hàng mẫu
        if not db.query(KhachHang).first():
            sample_customers = [
                KhachHang(
                    ma_khach_hang="KH001",
                    ten="Công ty TNHH Vận tải Sài Gòn",
                    ma_so_thue="0123456789",
                    email="contact@saigontrans.com",
                    so_dien_thoai="0901234567",
                    dia_chi="123 Nguyễn Văn Cừ, Q.5, TP.HCM"
                ),
                KhachHang(
                    ma_khach_hang="KH002", 
                    ten="Công ty CP Logistics Hà Nội",
                    ma_so_thue="0987654321",
                    email="info@hanoi-logistics.com",
                    so_dien_thoai="0912345678",
                    dia_chi="456 Trần Hưng Đạo, Hoàn Kiếm, Hà Nội"
                )
            ]
            db.add_all(sample_customers)
        
        # Thêm tài xế mẫu
        if not db.query(TaiXe).first():
            sample_drivers = [
                TaiXe(
                    ma_tai_xe="TX001",
                    ho_ten="Nguyễn Văn An",
                    so_dien_thoai="0901111111",
                    so_bang_lai="B123456789",
                    trang_thai="Sẵn sàng"
                ),
                TaiXe(
                    ma_tai_xe="TX002",
                    ho_ten="Trần Văn Bình", 
                    so_dien_thoai="0902222222",
                    so_bang_lai="B987654321",
                    trang_thai="Sẵn sàng"
                )
            ]
            db.add_all(sample_drivers)
        
        # Thêm đầu kéo mẫu
        if not db.query(DauKeo).first():
            sample_tractors = [
                DauKeo(ma_dau_keo="DK001", bien_so="59C-12345", trang_thai="Sẵn sàng"),
                DauKeo(ma_dau_keo="DK002", bien_so="51C-67890", trang_thai="Sẵn sàng")
            ]
            db.add_all(sample_tractors)
        
        # Thêm rơ mooc mẫu
        if not db.query(RoMooc).first():
            sample_trailers = [
                RoMooc(ma_ro_mooc="RM001", bien_so="59R-11111", trang_thai="Sẵn sàng"),
                RoMooc(ma_ro_mooc="RM002", bien_so="51R-22222", trang_thai="Sẵn sàng")
            ]
            db.add_all(sample_trailers)
        
        db.commit()
        print("✅ Dữ liệu mẫu đã được thêm thành công!")
        
    except Exception as e:
        print(f"❌ Lỗi khi thêm dữ liệu mẫu: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    init_database()
    seed_sample_data()
