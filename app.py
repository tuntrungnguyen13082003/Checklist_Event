import streamlit as st
from datetime import datetime
import os
import re

# 1. Cấu hình trang web
st.set_page_config(page_title="Solar Checklist Event", page_icon="☀️")

st.title("☀️ Solar Checklist Event (Python Version)")
st.write("Phiên bản chạy trên Localhost - Có Ảnh Mẫu Hướng Dẫn")

# --- CẤU HÌNH THƯ MỤC ẢNH MẪU ---
SAMPLE_FOLDER = "Ref_image" # Tên thư mục chứa ảnh mẫu

# 2. Danh sách câu hỏi kiểm tra
# Đã thêm trường 'sample_img' để chứa tên file ảnh mẫu
QUESTIONS = [
    { 
        "id": 1, 
        "title": "1. Ảnh tổng quan Inverter, Tủ AC Solar", 
        "desc": "Có bị chất đồ dễ gây cháy không?",
        "sample_img": "Ref_1.jpg" # Tên file ảnh bạn để trong thư mục anh_mau
    },
    { 
        "id": 2, 
        "title": "2. Ảnh các đầu MC4 ở tủ AC", 
        "desc": "Có bị biến dạng không? (Chảy nhựa,...)",
        "sample_img": "Ref_2.jpg"
    },
    { 
        "id": 3, 
        "title": "3. Ảnh các đầu MC4 ở Inverter", 
        "desc": "Có bị biến dạng không? (chảy nhựa,...)",
        "sample_img": "Ref_3.jpg"
    },
    { 
        "id": 4, 
        "title": "4. Ảnh mở cửa tủ AC Solar", 
        "desc": "Chụp ảnh trong tủ AC Solar",
        "sample_img": "Ref_4.jpg"
    },
    { 
        "id": 5, 
        "title": "5. Ảnh đấu nối Solar và tủ MSB Cửa hàng", 
        "desc": "Phần đấu nối có khả năng phát nhiệt không?",
        "sample_img": "Ref_5.jpg"
    },
]

# Tạo thư mục lưu ảnh upload nếu chưa có
save_folder = "upload_image"
if not os.path.exists(save_folder):
    os.makedirs(save_folder)

# 3. Tạo Form nhập liệu
with st.form("checklist_form"):
    # Nhập tên dự án
    project_name = st.text_input("Tên Dự Án / Khách Hàng")
    
    uploaded_data = {}

    # Vòng lặp tạo các mục kiểm tra
    for q in QUESTIONS:
        st.divider() 
        st.subheader(q["title"])
        
        # --- PHẦN HIỂN THỊ ẢNH MẪU (MỚI THÊM) ---
        # Dùng expander để thu gọn, tránh làm rối mắt nếu người dùng không cần xem
        with st.expander("📸 Xem ảnh mẫu hướng dẫn (Click để mở)"):
            st.info(f"Yêu cầu: {q['desc']}") # Đưa mô tả vào trong này luôn
            
            # Kiểm tra xem file ảnh mẫu có tồn tại không
            img_path = os.path.join(SAMPLE_FOLDER, q.get("sample_img", ""))
            
            if os.path.exists(img_path):
                # Hiển thị ảnh mẫu, width giúp ảnh không quá to trên điện thoại
                st.image(img_path, caption="Ảnh mẫu tiêu chuẩn", width=400) 
            else:
                st.warning(f"⚠️ Chưa cập nhật file ảnh mẫu: {q.get('sample_img')}")
        
        # --- PHẦN CAMERA ---
        img_file = st.camera_input(f"Chụp ảnh cho mục {q['id']}", key=q["id"])
        
        if img_file is not None:
            uploaded_data[q["title"]] = img_file 
            st.success(f"Đã chụp ảnh: {q['title']} ✅")

    # Nút gửi báo cáo
    submitted = st.form_submit_button("Lưu Báo Cáo", type="primary")

    if submitted:
        if not project_name:
            st.error("Vui lòng nhập tên dự án!")
        else:
            st.balloons() 
            st.success(f"Đã lưu dữ liệu cho dự án: {project_name}")
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_text = f"BÁO CÁO: {project_name}\nThời gian: {timestamp}\n\n"
            
            for title, img in uploaded_data.items():
                clean_name = title.replace(". ", "_")
                clean_name = re.sub(r'[:/\\*?"<>|]', '', clean_name)
                
                file_name = f"{save_folder}/{clean_name}_{timestamp}.jpg"
                
                with open(file_name, "wb") as f:
                    f.write(img.getbuffer())
                
                report_text += f"[OK] {title}\n -> Đã lưu tại: {file_name}\n\n"
            
            st.text_area("Nội dung báo cáo:", report_text, height=300)
            st.info(f"Ảnh đã được lưu vào thư mục: {os.path.abspath(save_folder)}")