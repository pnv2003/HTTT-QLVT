import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import json

# Configuration
API_BASE_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Hệ Thống Quản Lý Vận Tải",
    page_icon="🚛",
    layout="wide"
)

def make_api_request(method, endpoint, data=None):
    """Helper function to make API requests"""
    url = f"{API_BASE_URL}{endpoint}"
    try:
        if method == "GET":
            response = requests.get(url)
        elif method == "POST":
            response = requests.post(url, json=data)
        elif method == "PUT":
            response = requests.put(url, json=data)
        elif method == "DELETE":
            response = requests.delete(url)
        
        if response.status_code in [200, 201]:
            return response.json()
        else:
            st.error(f"Lỗi API: {response.status_code}")
            return None
    except requests.exceptions.ConnectionError:
        st.error("Không thể kết nối đến server. Vui lòng kiểm tra API server có đang chạy không.")
        return None
    except Exception as e:
        st.error(f"Lỗi: {str(e)}")
        return None

def main():
    st.title("🚛 Hệ Thống Quản Lý Vận Tải")
    st.sidebar.title("Menu Chức Năng")
    
    # Sidebar menu
    menu_options = [
        "📊 Tổng quan",
        "👥 Quản lý Khách hàng", 
        "🚗 Quản lý Tài xế",
        "🚚 Quản lý Xe",
        "📦 Quản lý Đơn hàng",
        "🎯 Điều phối",
        "🛣️ Quản lý Chuyến"
    ]
    
    choice = st.sidebar.selectbox("Chọn chức năng:", menu_options)
    
    if choice == "📊 Tổng quan":
        show_dashboard()
    elif choice == "👥 Quản lý Khách hàng":
        manage_customers()
    elif choice == "🚗 Quản lý Tài xế":
        manage_drivers()
    elif choice == "🚚 Quản lý Xe":
        manage_vehicles()
    elif choice == "📦 Quản lý Đơn hàng":
        manage_orders()
    elif choice == "🎯 Điều phối":
        dispatch_management()
    elif choice == "🛣️ Quản lý Chuyến":
        manage_trips()

def show_dashboard():
    """Dashboard tổng quan"""
    st.header("📊 Tổng quan Hệ thống")
    
    col1, col2, col3, col4 = st.columns(4)
    
    # Get data for dashboard
    customers = make_api_request("GET", "/khach-hang")
    drivers = make_api_request("GET", "/tai-xe") 
    orders = make_api_request("GET", "/don-hang")
    trips = make_api_request("GET", "/chuyen-xe")
    
    if customers:
        col1.metric("Tổng Khách hàng", len(customers))
    if drivers:
        col2.metric("Tổng Tài xế", len(drivers))
    if orders:
        col3.metric("Tổng Đơn hàng", len(orders))
    if trips:
        col4.metric("Tổng Chuyến xe", len(trips))
    
    st.subheader("Trạng thái Hệ thống")
    st.info("Hệ thống đang hoạt động bình thường 🟢")

def manage_customers():
    """Quản lý khách hàng"""
    st.header("👥 Quản lý Khách hàng")
    
    tab1, tab2 = st.tabs(["Danh sách Khách hàng", "Thêm Khách hàng mới"])
    
    with tab1:
        st.subheader("Danh sách Khách hàng")
        customers = make_api_request("GET", "/khach-hang")
        
        if customers:
            df = pd.DataFrame(customers)
            df['ngay_tao'] = pd.to_datetime(df['ngay_tao']).dt.strftime('%d/%m/%Y %H:%M')
            
            st.dataframe(
                df[['ma_khach_hang', 'ten', 'ma_so_thue', 'email', 'so_dien_thoai', 'dia_chi', 'ngay_tao']], 
                use_container_width=True
            )
            
            # Actions for existing customers
            st.subheader("Hành động")
            col1, col2 = st.columns(2)
            
            with col1:
                customer_to_delete = st.selectbox(
                    "Chọn khách hàng cần xóa:",
                    options=[c['ma_khach_hang'] for c in customers],
                    format_func=lambda x: f"{x} - {next(c['ten'] for c in customers if c['ma_khach_hang'] == x)}"
                )
                
                if st.button("🗑️ Xóa Khách hàng", type="secondary"):
                    result = make_api_request("DELETE", f"/khach-hang/{customer_to_delete}")
                    if result:
                        st.success("Xóa khách hàng thành công!")
                        st.rerun()
        else:
            st.info("Chưa có khách hàng nào trong hệ thống.")
    
    with tab2:
        st.subheader("Thêm Khách hàng mới")
        
        with st.form("add_customer_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                ma_khach_hang = st.text_input("Mã Khách hàng *", placeholder="VD: KH001")
                ten = st.text_input("Tên Khách hàng *", placeholder="VD: Công ty ABC")
                ma_so_thue = st.text_input("Mã số thuế", placeholder="VD: 0123456789")
                email = st.text_input("Email", placeholder="contact@company.com")
            
            with col2:
                so_dien_thoai = st.text_input("Số điện thoại", placeholder="0901234567")
                dia_chi = st.text_area("Địa chỉ", placeholder="Nhập địa chỉ đầy đủ")
            
            submitted = st.form_submit_button("➕ Thêm Khách hàng", type="primary")
            
            if submitted:
                if ma_khach_hang and ten:
                    customer_data = {
                        "ma_khach_hang": ma_khach_hang,
                        "ten": ten,
                        "ma_so_thue": ma_so_thue if ma_so_thue else None,
                        "email": email if email else None,
                        "so_dien_thoai": so_dien_thoai if so_dien_thoai else None,
                        "dia_chi": dia_chi if dia_chi else None
                    }
                    
                    result = make_api_request("POST", "/khach-hang", customer_data)
                    if result:
                        st.success("Thêm khách hàng thành công!")
                        st.rerun()
                else:
                    st.error("Vui lòng nhập đầy đủ các trường bắt buộc (*)")

def manage_drivers():
    """Quản lý tài xế"""
    st.header("🚗 Quản lý Tài xế")
    
    tab1, tab2 = st.tabs(["Danh sách Tài xế", "Thêm Tài xế mới"])
    
    with tab1:
        st.subheader("Danh sách Tài xế")
        drivers = make_api_request("GET", "/tai-xe")
        
        if drivers:
            df = pd.DataFrame(drivers)
            df['ngay_tao'] = pd.to_datetime(df['ngay_tao']).dt.strftime('%d/%m/%Y %H:%M')
            
            st.dataframe(
                df[['ma_tai_xe', 'ho_ten', 'so_dien_thoai', 'so_bang_lai', 'trang_thai', 'ngay_tao']], 
                use_container_width=True
            )
            
            # Actions
            st.subheader("Hành động")
            driver_to_delete = st.selectbox(
                "Chọn tài xế cần xóa:",
                options=[d['ma_tai_xe'] for d in drivers],
                format_func=lambda x: f"{x} - {next(d['ho_ten'] for d in drivers if d['ma_tai_xe'] == x)}"
            )
            
            if st.button("🗑️ Xóa Tài xế", type="secondary"):
                result = make_api_request("DELETE", f"/tai-xe/{driver_to_delete}")
                if result:
                    st.success("Xóa tài xế thành công!")
                    st.rerun()
        else:
            st.info("Chưa có tài xế nào trong hệ thống.")
    
    with tab2:
        st.subheader("Thêm Tài xế mới")
        
        with st.form("add_driver_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                ma_tai_xe = st.text_input("Mã Tài xế *", placeholder="VD: TX001")
                ho_ten = st.text_input("Họ tên *", placeholder="VD: Nguyễn Văn A")
                so_dien_thoai = st.text_input("Số điện thoại", placeholder="0901234567")
            
            with col2:
                so_bang_lai = st.text_input("Số bằng lái", placeholder="VD: B123456789")
                trang_thai = st.selectbox("Trạng thái", ["Sẵn sàng", "Bận", "Nghỉ"])
            
            submitted = st.form_submit_button("➕ Thêm Tài xế", type="primary")
            
            if submitted:
                if ma_tai_xe and ho_ten:
                    driver_data = {
                        "ma_tai_xe": ma_tai_xe,
                        "ho_ten": ho_ten,
                        "so_dien_thoai": so_dien_thoai if so_dien_thoai else None,
                        "so_bang_lai": so_bang_lai if so_bang_lai else None,
                        "trang_thai": trang_thai
                    }
                    
                    result = make_api_request("POST", "/tai-xe", driver_data)
                    if result:
                        st.success("Thêm tài xế thành công!")
                        st.rerun()
                else:
                    st.error("Vui lòng nhập đầy đủ các trường bắt buộc (*)")

def manage_vehicles():
    """Quản lý xe"""
    st.header("🚚 Quản lý Xe")
    
    vehicle_type = st.selectbox("Chọn loại xe:", ["Đầu kéo", "Rơ mooc"])
    
    if vehicle_type == "Đầu kéo":
        manage_tractors()
    else:
        manage_trailers()

def manage_tractors():
    """Quản lý đầu kéo"""
    st.subheader("🚛 Quản lý Đầu kéo")
    
    tab1, tab2 = st.tabs(["Danh sách Đầu kéo", "Thêm Đầu kéo mới"])
    
    with tab1:
        tractors = make_api_request("GET", "/dau-keo")
        
        if tractors:
            df = pd.DataFrame(tractors)
            df['ngay_tao'] = pd.to_datetime(df['ngay_tao']).dt.strftime('%d/%m/%Y %H:%M')
            
            st.dataframe(
                df[['ma_dau_keo', 'bien_so', 'trang_thai', 'ngay_tao']], 
                use_container_width=True
            )
            
            # Actions
            st.subheader("Hành động")
            tractor_to_delete = st.selectbox(
                "Chọn đầu kéo cần xóa:",
                options=[t['ma_dau_keo'] for t in tractors],
                format_func=lambda x: f"{x} - {next(t['bien_so'] for t in tractors if t['ma_dau_keo'] == x)}"
            )
            
            if st.button("🗑️ Xóa Đầu kéo", type="secondary"):
                result = make_api_request("DELETE", f"/dau-keo/{tractor_to_delete}")
                if result:
                    st.success("Xóa đầu kéo thành công!")
                    st.rerun()
        else:
            st.info("Chưa có đầu kéo nào trong hệ thống.")
    
    with tab2:
        st.subheader("Thêm Đầu kéo mới")
        
        with st.form("add_tractor_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                ma_dau_keo = st.text_input("Mã Đầu kéo *", placeholder="VD: DK001")
                bien_so = st.text_input("Biển số *", placeholder="VD: 59C-12345")
            
            with col2:
                trang_thai = st.selectbox("Trạng thái", ["Sẵn sàng", "Đang chạy", "Bảo trì"])
            
            submitted = st.form_submit_button("➕ Thêm Đầu kéo", type="primary")
            
            if submitted:
                if ma_dau_keo and bien_so:
                    tractor_data = {
                        "ma_dau_keo": ma_dau_keo,
                        "bien_so": bien_so,
                        "trang_thai": trang_thai
                    }
                    
                    result = make_api_request("POST", "/dau-keo", tractor_data)
                    if result:
                        st.success("Thêm đầu kéo thành công!")
                        st.rerun()
                else:
                    st.error("Vui lòng nhập đầy đủ các trường bắt buộc (*)")

def manage_trailers():
    """Quản lý rơ mooc"""
    st.subheader("🚚 Quản lý Rơ mooc")
    
    tab1, tab2 = st.tabs(["Danh sách Rơ mooc", "Thêm Rơ mooc mới"])
    
    with tab1:
        trailers = make_api_request("GET", "/ro-mooc")
        
        if trailers:
            df = pd.DataFrame(trailers)
            df['ngay_tao'] = pd.to_datetime(df['ngay_tao']).dt.strftime('%d/%m/%Y %H:%M')
            
            st.dataframe(
                df[['ma_ro_mooc', 'bien_so', 'trang_thai', 'ngay_tao']], 
                use_container_width=True
            )
            
            # Actions
            st.subheader("Hành động")
            trailer_to_delete = st.selectbox(
                "Chọn rơ mooc cần xóa:",
                options=[t['ma_ro_mooc'] for t in trailers],
                format_func=lambda x: f"{x} - {next(t['bien_so'] for t in trailers if t['ma_ro_mooc'] == x)}"
            )
            
            if st.button("🗑️ Xóa Rơ mooc", type="secondary"):
                result = make_api_request("DELETE", f"/ro-mooc/{trailer_to_delete}")
                if result:
                    st.success("Xóa rơ mooc thành công!")
                    st.rerun()
        else:
            st.info("Chưa có rơ mooc nào trong hệ thống.")
    
    with tab2:
        st.subheader("Thêm Rơ mooc mới")
        
        with st.form("add_trailer_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                ma_ro_mooc = st.text_input("Mã Rơ mooc *", placeholder="VD: RM001")
                bien_so = st.text_input("Biển số *", placeholder="VD: 59R-11111")
            
            with col2:
                trang_thai = st.selectbox("Trạng thái", ["Sẵn sàng", "Đang chạy", "Bảo trì"])
            
            submitted = st.form_submit_button("➕ Thêm Rơ mooc", type="primary")
            
            if submitted:
                if ma_ro_mooc and bien_so:
                    trailer_data = {
                        "ma_ro_mooc": ma_ro_mooc,
                        "bien_so": bien_so,
                        "trang_thai": trang_thai
                    }
                    
                    result = make_api_request("POST", "/ro-mooc", trailer_data)
                    if result:
                        st.success("Thêm rơ mooc thành công!")
                        st.rerun()
                else:
                    st.error("Vui lòng nhập đầy đủ các trường bắt buộc (*)")

def manage_orders():
    """Quản lý đơn hàng"""
    st.header("📦 Quản lý Đơn hàng")
    
    tab1, tab2 = st.tabs(["Danh sách Đơn hàng", "Thêm Đơn hàng mới"])
    
    with tab1:
        st.subheader("Danh sách Đơn hàng")
        orders = make_api_request("GET", "/don-hang")
        
        if orders:
            df = pd.DataFrame(orders)
            df['ngay_tao'] = pd.to_datetime(df['ngay_tao']).dt.strftime('%d/%m/%Y %H:%M')
            if 'ngay_van_chuyen' in df.columns:
                df['ngay_van_chuyen'] = pd.to_datetime(df['ngay_van_chuyen']).dt.strftime('%d/%m/%Y')
            
            st.dataframe(df, use_container_width=True)
            
            # Actions
            st.subheader("Hành động")
            order_to_delete = st.selectbox(
                "Chọn đơn hàng cần xóa:",
                options=[o['ma_booking'] for o in orders]
            )
            
            if st.button("🗑️ Xóa Đơn hàng", type="secondary"):
                result = make_api_request("DELETE", f"/don-hang/{order_to_delete}")
                if result:
                    st.success("Xóa đơn hàng thành công!")
                    st.rerun()
        else:
            st.info("Chưa có đơn hàng nào trong hệ thống.")
    
    with tab2:
        st.subheader("Thêm Đơn hàng mới")
        
        # Get customers for dropdown
        customers = make_api_request("GET", "/khach-hang")
        
        if not customers:
            st.warning("Cần có ít nhất một khách hàng trong hệ thống để tạo đơn hàng.")
            return
        
        with st.form("add_order_form"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                ma_booking = st.text_input("Mã Booking *", placeholder="VD: BK001")
                loai_booking = st.selectbox("Loại Booking", ["Import", "Export", "Nội địa"])
                ma_khach_hang = st.selectbox(
                    "Khách hàng *",
                    options=[c['ma_khach_hang'] for c in customers],
                    format_func=lambda x: f"{x} - {next(c['ten'] for c in customers if c['ma_khach_hang'] == x)}"
                )
                so_luong_container = st.number_input("Số lượng container", min_value=1, value=1)
            
            with col2:
                loai_container = st.selectbox("Loại container", ["20ft", "40ft", "45ft"])
                container_kho_lanh = st.selectbox("Container khô/lạnh", ["Khô", "Lạnh"])
                dia_diem_nhan = st.text_input("Địa điểm nhận", placeholder="VD: Cảng Sài Gòn")
                dia_diem_giao = st.text_input("Địa điểm giao", placeholder="VD: Khu công nghiệp ABC")
            
            with col3:
                ngay_van_chuyen = st.date_input("Ngày vận chuyển")
                gio_closing = st.time_input("Giờ closing")
                trang_thai = st.selectbox("Trạng thái", ["Chờ xử lý", "Đã giao", "Đang vận chuyển"])
            
            submitted = st.form_submit_button("➕ Thêm Đơn hàng", type="primary")
            
            if submitted:
                if ma_booking and ma_khach_hang:
                    order_data = {
                        "ma_booking": ma_booking,
                        "loai_booking": loai_booking,
                        "ma_khach_hang": ma_khach_hang,
                        "so_luong_container": so_luong_container,
                        "loai_container": loai_container,
                        "container_kho_lanh": container_kho_lanh,
                        "dia_diem_nhan": dia_diem_nhan if dia_diem_nhan else None,
                        "dia_diem_giao": dia_diem_giao if dia_diem_giao else None,
                        "ngay_van_chuyen": ngay_van_chuyen.isoformat() if ngay_van_chuyen else None,
                        "gio_closing": str(gio_closing) if gio_closing else None,
                        "trang_thai": trang_thai
                    }
                    
                    result = make_api_request("POST", "/don-hang", order_data)
                    if result:
                        st.success("Thêm đơn hàng thành công!")
                        st.rerun()
                else:
                    st.error("Vui lòng nhập đầy đủ các trường bắt buộc (*)")

def dispatch_management():
    """Điều phối"""
    st.header("🎯 Điều phối")
    
    st.subheader("Tạo chuyến xe mới")
    
    # Get available resources
    drivers = make_api_request("GET", "/tai-xe")
    tractors = make_api_request("GET", "/dau-keo")
    trailers = make_api_request("GET", "/ro-mooc")
    orders = make_api_request("GET", "/don-hang")
    
    if not all([drivers, tractors, trailers, orders]):
        st.warning("Cần có đầy đủ tài xế, đầu kéo, rơ mooc và đơn hàng để thực hiện điều phối.")
        return
    
    # Filter available resources
    available_drivers = [d for d in drivers if d['trang_thai'] == 'Sẵn sàng']
    available_tractors = [t for t in tractors if t['trang_thai'] == 'Sẵn sàng']
    available_trailers = [t for t in trailers if t['trang_thai'] == 'Sẵn sàng']
    pending_orders = [o for o in orders if o['trang_thai'] == 'Chờ xử lý']
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Tài nguyên khả dụng")
        st.write(f"🚗 Tài xế sẵn sàng: {len(available_drivers)}")
        st.write(f"🚛 Đầu kéo sẵn sàng: {len(available_tractors)}")
        st.write(f"🚚 Rơ mooc sẵn sàng: {len(available_trailers)}")
        st.write(f"📦 Đơn hàng chờ xử lý: {len(pending_orders)}")
    
    with col2:
        with st.form("dispatch_form"):
            ma_chuyen = st.text_input("Mã chuyến *", placeholder="VD: CX001")
            
            if available_drivers:
                selected_driver = st.selectbox(
                    "Chọn tài xế:",
                    options=[d['ma_tai_xe'] for d in available_drivers],
                    format_func=lambda x: f"{x} - {next(d['ho_ten'] for d in available_drivers if d['ma_tai_xe'] == x)}"
                )
            else:
                st.warning("Không có tài xế nào sẵn sàng")
                selected_driver = None
            
            if available_tractors:
                selected_tractor = st.selectbox(
                    "Chọn đầu kéo:",
                    options=[t['ma_dau_keo'] for t in available_tractors],
                    format_func=lambda x: f"{x} - {next(t['bien_so'] for t in available_tractors if t['ma_dau_keo'] == x)}"
                )
            else:
                st.warning("Không có đầu kéo nào sẵn sàng")
                selected_tractor = None
            
            if available_trailers:
                selected_trailer = st.selectbox(
                    "Chọn rơ mooc:",
                    options=[t['ma_ro_mooc'] for t in available_trailers],
                    format_func=lambda x: f"{x} - {next(t['bien_so'] for t in available_trailers if t['ma_ro_mooc'] == x)}"
                )
            else:
                st.warning("Không có rơ mooc nào sẵn sàng")
                selected_trailer = None
            
            if pending_orders:
                selected_order = st.selectbox(
                    "Chọn đơn hàng:",
                    options=[o['ma_booking'] for o in pending_orders]
                )
            else:
                st.warning("Không có đơn hàng nào chờ xử lý")
                selected_order = None
            
            col_date1, col_time1 = st.columns(2)
            with col_date1:
                ngay_bat_dau_date = st.date_input("Ngày bắt đầu")
            with col_time1:
                ngay_bat_dau_time = st.time_input("Giờ bắt đầu")
            
            col_date2, col_time2 = st.columns(2)
            with col_date2:
                ngay_ket_thuc_date = st.date_input("Ngày kết thúc (dự kiến)")
            with col_time2:
                ngay_ket_thuc_time = st.time_input("Giờ kết thúc (dự kiến)")
            
            submitted = st.form_submit_button("🎯 Tạo chuyến xe", type="primary")
            
            if submitted:
                if all([ma_chuyen, selected_driver, selected_tractor, selected_trailer, selected_order]):
                    # Combine date and time for datetime
                    from datetime import datetime, time as dt_time
                    
                    if ngay_bat_dau_date and ngay_bat_dau_time:
                        ngay_bat_dau = datetime.combine(ngay_bat_dau_date, ngay_bat_dau_time)
                    else:
                        ngay_bat_dau = None
                    
                    if ngay_ket_thuc_date and ngay_ket_thuc_time:
                        ngay_ket_thuc = datetime.combine(ngay_ket_thuc_date, ngay_ket_thuc_time)
                    else:
                        ngay_ket_thuc = None
                    
                    trip_data = {
                        "ma_chuyen": ma_chuyen,
                        "ma_tai_xe": selected_driver,
                        "ma_dau_keo": selected_tractor,
                        "ma_ro_mooc": selected_trailer,
                        "ma_booking": selected_order,
                        "ngay_bat_dau": ngay_bat_dau.isoformat() if ngay_bat_dau else None,
                        "ngay_ket_thuc": ngay_ket_thuc.isoformat() if ngay_ket_thuc else None,
                        "trang_thai": "Đang chuẩn bị"
                    }
                    
                    result = make_api_request("POST", "/chuyen-xe", trip_data)
                    if result:
                        st.success("Tạo chuyến xe thành công!")
                        st.rerun()
                else:
                    st.error("Vui lòng chọn đầy đủ tài nguyên để tạo chuyến xe")

def manage_trips():
    """Quản lý chuyến xe"""
    st.header("🛣️ Quản lý Chuyến xe")
    
    trips = make_api_request("GET", "/chuyen-xe")
    
    if trips:
        st.subheader("Danh sách Chuyến xe")
        df = pd.DataFrame(trips)
        
        # Format datetime columns
        for col in ['ngay_bat_dau', 'ngay_ket_thuc', 'ngay_tao']:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col]).dt.strftime('%d/%m/%Y %H:%M')
        
        st.dataframe(df, use_container_width=True)
        
        # Trip status update
        st.subheader("Cập nhật trạng thái chuyến")
        
        col1, col2 = st.columns(2)
        
        with col1:
            trip_to_update = st.selectbox(
                "Chọn chuyến cần cập nhật:",
                options=[t['ma_chuyen'] for t in trips]
            )
        
        with col2:
            new_status = st.selectbox(
                "Trạng thái mới:",
                ["Đang chuẩn bị", "Đang chạy", "Hoàn thành"]
            )
        
        if st.button("🔄 Cập nhật trạng thái", type="primary"):
            update_data = {"trang_thai": new_status}
            result = make_api_request("PUT", f"/chuyen-xe/{trip_to_update}", update_data)
            if result:
                st.success("Cập nhật trạng thái chuyến xe thành công!")
                st.rerun()
        
        # Delete trip
        st.subheader("Xóa chuyến xe")
        trip_to_delete = st.selectbox(
            "Chọn chuyến cần xóa:",
            options=[t['ma_chuyen'] for t in trips],
            key="delete_trip"
        )
        
        if st.button("🗑️ Xóa chuyến xe", type="secondary"):
            result = make_api_request("DELETE", f"/chuyen-xe/{trip_to_delete}")
            if result:
                st.success("Xóa chuyến xe thành công!")
                st.rerun()
    else:
        st.info("Chưa có chuyến xe nào trong hệ thống.")
        st.write("Vui lòng sử dụng chức năng **Điều phối** để tạo chuyến xe mới.")

if __name__ == "__main__":
    main()
