#!/bin/bash
# Start both backend and frontend
cd /app/backend && uvicorn main:app --host 0.0.0.0 --port 8000 &
cd /app/frontend && streamlit run app.py --server.port 8501 --server.address 0.0.0.0 --server.headless true
