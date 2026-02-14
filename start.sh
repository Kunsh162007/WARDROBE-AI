#!/bin/bash
echo "🚀 Starting EcoStyle AI Services..."

# 1. Start Backend in the background
echo "📡 Starting Backend API on port 8000..."
cd /app/backend && uvicorn main:app --host 0.0.0.0 --port 8000 > /app/backend.log 2>&1 &

# 2. Wait for Backend
echo "⏳ Waiting for Backend to initialize..."
sleep 5

# 3. Start Frontend in the foreground
echo "🎨 Starting Frontend UI on port 7860..."
cd /app/frontend && streamlit run app.py --server.port 7860 --server.address 0.0.0.0 --server.headless true --server.enableCORS false --server.enableXsrfProtection false
