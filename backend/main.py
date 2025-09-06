from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import sys
import os

# Add paths to sys.path
current_dir = os.path.dirname(__file__)
database_dir = os.path.join(current_dir, '..', 'database')
backend_dir = current_dir

sys.path.append(database_dir)
sys.path.append(backend_dir)

from models import get_db, KhachHang, TaiXe, DauKeo, RoMooc, DonHang, ChuyenXe
from schemas import *

app = FastAPI(title="Hệ Thống Quản Lý Vận Tải", description="Transport Management System API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== KHÁCH HÀNG APIs =====
@app.get("/khach-hang", response_model=list[KhachHangResponse])
def get_all_khach_hang(db: Session = Depends(get_db)):
    return db.query(KhachHang).all()

@app.post("/khach-hang", response_model=KhachHangResponse)
def create_khach_hang(khach_hang: KhachHangCreate, db: Session = Depends(get_db)):
    db_khach_hang = KhachHang(**khach_hang.dict())
    db.add(db_khach_hang)
    db.commit()
    db.refresh(db_khach_hang)
    return db_khach_hang

@app.put("/khach-hang/{ma_khach_hang}", response_model=KhachHangResponse)
def update_khach_hang(ma_khach_hang: str, khach_hang: KhachHangUpdate, db: Session = Depends(get_db)):
    db_khach_hang = db.query(KhachHang).filter(KhachHang.ma_khach_hang == ma_khach_hang).first()
    if not db_khach_hang:
        raise HTTPException(status_code=404, detail="Không tìm thấy khách hàng")
    
    for field, value in khach_hang.dict(exclude_unset=True).items():
        setattr(db_khach_hang, field, value)
    
    db.commit()
    db.refresh(db_khach_hang)
    return db_khach_hang

@app.delete("/khach-hang/{ma_khach_hang}")
def delete_khach_hang(ma_khach_hang: str, db: Session = Depends(get_db)):
    db_khach_hang = db.query(KhachHang).filter(KhachHang.ma_khach_hang == ma_khach_hang).first()
    if not db_khach_hang:
        raise HTTPException(status_code=404, detail="Không tìm thấy khách hàng")
    
    db.delete(db_khach_hang)
    db.commit()
    return {"message": "Xóa khách hàng thành công"}

# ===== TÀI XẾ APIs =====
@app.get("/tai-xe", response_model=list[TaiXeResponse])
def get_all_tai_xe(db: Session = Depends(get_db)):
    return db.query(TaiXe).all()

@app.post("/tai-xe", response_model=TaiXeResponse)
def create_tai_xe(tai_xe: TaiXeCreate, db: Session = Depends(get_db)):
    db_tai_xe = TaiXe(**tai_xe.dict())
    db.add(db_tai_xe)
    db.commit()
    db.refresh(db_tai_xe)
    return db_tai_xe

@app.put("/tai-xe/{ma_tai_xe}", response_model=TaiXeResponse)
def update_tai_xe(ma_tai_xe: str, tai_xe: TaiXeUpdate, db: Session = Depends(get_db)):
    db_tai_xe = db.query(TaiXe).filter(TaiXe.ma_tai_xe == ma_tai_xe).first()
    if not db_tai_xe:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài xế")
    
    for field, value in tai_xe.dict(exclude_unset=True).items():
        setattr(db_tai_xe, field, value)
    
    db.commit()
    db.refresh(db_tai_xe)
    return db_tai_xe

@app.delete("/tai-xe/{ma_tai_xe}")
def delete_tai_xe(ma_tai_xe: str, db: Session = Depends(get_db)):
    db_tai_xe = db.query(TaiXe).filter(TaiXe.ma_tai_xe == ma_tai_xe).first()
    if not db_tai_xe:
        raise HTTPException(status_code=404, detail="Không tìm thấy tài xế")
    
    db.delete(db_tai_xe)
    db.commit()
    return {"message": "Xóa tài xế thành công"}

# ===== ĐẦU KÉO APIs =====
@app.get("/dau-keo", response_model=list[DauKeoResponse])
def get_all_dau_keo(db: Session = Depends(get_db)):
    return db.query(DauKeo).all()

@app.post("/dau-keo", response_model=DauKeoResponse)
def create_dau_keo(dau_keo: DauKeoCreate, db: Session = Depends(get_db)):
    db_dau_keo = DauKeo(**dau_keo.dict())
    db.add(db_dau_keo)
    db.commit()
    db.refresh(db_dau_keo)
    return db_dau_keo

@app.put("/dau-keo/{ma_dau_keo}", response_model=DauKeoResponse)
def update_dau_keo(ma_dau_keo: str, dau_keo: DauKeoUpdate, db: Session = Depends(get_db)):
    db_dau_keo = db.query(DauKeo).filter(DauKeo.ma_dau_keo == ma_dau_keo).first()
    if not db_dau_keo:
        raise HTTPException(status_code=404, detail="Không tìm thấy đầu kéo")
    
    for field, value in dau_keo.dict(exclude_unset=True).items():
        setattr(db_dau_keo, field, value)
    
    db.commit()
    db.refresh(db_dau_keo)
    return db_dau_keo

@app.delete("/dau-keo/{ma_dau_keo}")
def delete_dau_keo(ma_dau_keo: str, db: Session = Depends(get_db)):
    db_dau_keo = db.query(DauKeo).filter(DauKeo.ma_dau_keo == ma_dau_keo).first()
    if not db_dau_keo:
        raise HTTPException(status_code=404, detail="Không tìm thấy đầu kéo")
    
    db.delete(db_dau_keo)
    db.commit()
    return {"message": "Xóa đầu kéo thành công"}

# ===== RƠ MOOC APIs =====
@app.get("/ro-mooc", response_model=list[RoMoocResponse])
def get_all_ro_mooc(db: Session = Depends(get_db)):
    return db.query(RoMooc).all()

@app.post("/ro-mooc", response_model=RoMoocResponse)
def create_ro_mooc(ro_mooc: RoMoocCreate, db: Session = Depends(get_db)):
    db_ro_mooc = RoMooc(**ro_mooc.dict())
    db.add(db_ro_mooc)
    db.commit()
    db.refresh(db_ro_mooc)
    return db_ro_mooc

@app.put("/ro-mooc/{ma_ro_mooc}", response_model=RoMoocResponse)
def update_ro_mooc(ma_ro_mooc: str, ro_mooc: RoMoocUpdate, db: Session = Depends(get_db)):
    db_ro_mooc = db.query(RoMooc).filter(RoMooc.ma_ro_mooc == ma_ro_mooc).first()
    if not db_ro_mooc:
        raise HTTPException(status_code=404, detail="Không tìm thấy rơ mooc")
    
    for field, value in ro_mooc.dict(exclude_unset=True).items():
        setattr(db_ro_mooc, field, value)
    
    db.commit()
    db.refresh(db_ro_mooc)
    return db_ro_mooc

@app.delete("/ro-mooc/{ma_ro_mooc}")
def delete_ro_mooc(ma_ro_mooc: str, db: Session = Depends(get_db)):
    db_ro_mooc = db.query(RoMooc).filter(RoMooc.ma_ro_mooc == ma_ro_mooc).first()
    if not db_ro_mooc:
        raise HTTPException(status_code=404, detail="Không tìm thấy rơ mooc")
    
    db.delete(db_ro_mooc)
    db.commit()
    return {"message": "Xóa rơ mooc thành công"}

# ===== ĐỀN HÀNG APIs =====
@app.get("/don-hang", response_model=list[DonHangResponse])
def get_all_don_hang(db: Session = Depends(get_db)):
    return db.query(DonHang).all()

@app.post("/don-hang", response_model=DonHangResponse)
def create_don_hang(don_hang: DonHangCreate, db: Session = Depends(get_db)):
    db_don_hang = DonHang(**don_hang.dict())
    db.add(db_don_hang)
    db.commit()
    db.refresh(db_don_hang)
    return db_don_hang

@app.put("/don-hang/{ma_booking}", response_model=DonHangResponse)
def update_don_hang(ma_booking: str, don_hang: DonHangUpdate, db: Session = Depends(get_db)):
    db_don_hang = db.query(DonHang).filter(DonHang.ma_booking == ma_booking).first()
    if not db_don_hang:
        raise HTTPException(status_code=404, detail="Không tìm thấy đơn hàng")
    
    for field, value in don_hang.dict(exclude_unset=True).items():
        setattr(db_don_hang, field, value)
    
    db.commit()
    db.refresh(db_don_hang)
    return db_don_hang

@app.delete("/don-hang/{ma_booking}")
def delete_don_hang(ma_booking: str, db: Session = Depends(get_db)):
    db_don_hang = db.query(DonHang).filter(DonHang.ma_booking == ma_booking).first()
    if not db_don_hang:
        raise HTTPException(status_code=404, detail="Không tìm thấy đơn hàng")
    
    db.delete(db_don_hang)
    db.commit()
    return {"message": "Xóa đơn hàng thành công"}

# ===== CHUYẾN XE APIs =====
@app.get("/chuyen-xe", response_model=list[ChuyenXeResponse])
def get_all_chuyen_xe(db: Session = Depends(get_db)):
    return db.query(ChuyenXe).all()

@app.post("/chuyen-xe", response_model=ChuyenXeResponse)
def create_chuyen_xe(chuyen_xe: ChuyenXeCreate, db: Session = Depends(get_db)):
    db_chuyen_xe = ChuyenXe(**chuyen_xe.dict())
    db.add(db_chuyen_xe)
    db.commit()
    db.refresh(db_chuyen_xe)
    return db_chuyen_xe

@app.put("/chuyen-xe/{ma_chuyen}", response_model=ChuyenXeResponse)
def update_chuyen_xe(ma_chuyen: str, chuyen_xe: ChuyenXeUpdate, db: Session = Depends(get_db)):
    db_chuyen_xe = db.query(ChuyenXe).filter(ChuyenXe.ma_chuyen == ma_chuyen).first()
    if not db_chuyen_xe:
        raise HTTPException(status_code=404, detail="Không tìm thấy chuyến xe")
    
    for field, value in chuyen_xe.dict(exclude_unset=True).items():
        setattr(db_chuyen_xe, field, value)
    
    db.commit()
    db.refresh(db_chuyen_xe)
    return db_chuyen_xe

@app.delete("/chuyen-xe/{ma_chuyen}")
def delete_chuyen_xe(ma_chuyen: str, db: Session = Depends(get_db)):
    db_chuyen_xe = db.query(ChuyenXe).filter(ChuyenXe.ma_chuyen == ma_chuyen).first()
    if not db_chuyen_xe:
        raise HTTPException(status_code=404, detail="Không tìm thấy chuyến xe")
    
    db.delete(db_chuyen_xe)
    db.commit()
    return {"message": "Xóa chuyến xe thành công"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
