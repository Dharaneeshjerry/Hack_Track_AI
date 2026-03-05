#!/bin/bash
# HackTrack AI - Setup & Run Script

echo "╔══════════════════════════════════════╗"
echo "║       HackTrack AI - Setup           ║"
echo "╚══════════════════════════════════════╝"

cd "$(dirname "$0")"

# Check Python
python3 --version || { echo "Python3 required!"; exit 1; }

echo ""
echo "📦 Installing dependencies..."
pip install streamlit fastapi uvicorn google-generativeai langchain langchain-google-genai \
    langchain-community chromadb pandas plotly requests python-jose passlib pydantic httpx \
    --break-system-packages --quiet 2>&1 | tail -5

echo ""
echo "🗄️  Initializing database..."
python3 -c "from database import init_db; init_db(); print('✅ Database ready!')"

echo ""
echo "🚀 Starting HackTrack AI..."
echo ""
echo "╔══════════════════════════════════════════╗"
echo "║  🌐 Open: http://localhost:8501           ║"
echo "║                                          ║"
echo "║  Demo Logins:                            ║"
echo "║  Student: S001 / student123              ║"
echo "║  Faculty: F001 / faculty123              ║"
echo "║  HOD:     H001 / hod123                  ║"
echo "╚══════════════════════════════════════════╝"
echo ""

streamlit run app.py --server.port 8501 --server.address 0.0.0.0
