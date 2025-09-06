#!/bin/bash

echo "🚀 Khởi động Hệ thống Quản lý Vận tải..."

# Initialize database
echo "📊 Khởi tạo database..."
cd database
python init_db.py
cd ..

echo "✅ Database đã được khởi tạo!"
echo ""
echo "🌐 Để chạy hệ thống:"
echo "1. Chạy Backend (FastAPI): uvicorn backend.main:app --reload --port 8000"
echo "2. Chạy Frontend (Streamlit): streamlit run frontend/main.py"
echo ""
echo "📖 Hoặc sử dụng VS Code Tasks để chạy tự động."
