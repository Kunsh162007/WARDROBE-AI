
# 🚀 Deploying Wardrobe AI

This guide explains how to run **Wardrobe AI** on any machine, whether for development or production.

## Prerequisites

- **Docker & Docker Compose** (Recommended)
- OR **Python 3.10+** (Manual Setup)
- [Google Gemini API Key](https://aistudio.google.com/app/apikey)

---

## 🐳 Option 1: Docker (Recommended)

The easiest way to run the full stack (Frontend + Backend + Database) is using Docker.

### 1. Configure Environment

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Edit `.env` and paste your Gemini API Key:

```
GEMINI_API_KEY=your_key_here
```

### 2. Run with Docker Compose

```bash
docker-compose up --build
```

This will start:

- **Backend API**: `http://localhost:8000`
- **Frontend App**: `http://localhost:8501`

To stop the app, press `Ctrl+C`.

---

## 🛠️ Option 2: Manual Setup

If you prefer running it without Docker:

### 1. Clone & Setup

```bash
git clone https://github.com/yourusername/wardrobe-ai.git
cd wardrobe-ai
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Add your GEMINI_API_KEY to .env
```

### 3. Start Backend

Open a terminal:

```bash
cd backend
uvicorn main:app --reload --port 8000
```

### 4. Start Frontend

Open a **new** terminal:

```bash
cd frontend
streamlit run app.py
```

Access the app at `http://localhost:8501`.

---

## ☁️ Option 3: Professional Cloud Deployment (Recommended)

Follow these steps exactly to get your app live for the hackathon judges.

### Step 1: Push to GitHub

1. Create a new **Public** repository on [GitHub](https://github.com/new).
2. Run these commands in your project folder:

   ```bash
   git init
   git add .
   git commit -m "Initial commit - Hackathon Ready 🚀"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

### Step 2: Deploy the Backend (Render)

1. Log in to [Render.com](https://dashboard.render.com).
2. Click **New +** → **Blueprint**.
3. Connect your GitHub repository.
4. Render will automatically detect `render.yaml` and set up the services.
5. **Critical:** Go to the `ecostyle-api` service → **Environment** → Add:
   - `GEMINI_API_KEY`: `your_actual_key_here`
6. Note down your API URL (e.g., `https://ecostyle-api.onrender.com`).

### Step 3: Deploy the Frontend (Streamlit Cloud)

1. Go to [share.streamlit.io](https://share.streamlit.io).
2. Click **New app** → Select your GitHub repo.
3. Set these paths:
   - **Main file path:** `frontend/app.py`
4. Click **Advanced settings** and add your secrets:

   ```toml
   API_URL = "https://your-backend-url.onrender.com"
   ```

5. Click **Deploy!**

---

## 📂 Deployment File Checklist

Ensure these files are present in your repository before deploying:

| File/Folder | Purpose | Required For |
|-------------|---------|--------------|
| `backend/` | API Logic & AI Models | All Deployments |
| `frontend/` | Streamlit UI | All Deployments |
| `requirements.txt` | Python Dependencies | All Deployments |
| `Dockerfile` | Container Build Instructions | Docker / Railway / Fly.io |
| `render.yaml` | Infrastructure Config | Render Blueprints |
| `start.sh` | Startup Script | Docker Entrypoint |
| `.env` | Secrets (API Keys) | Local Dev Only (Do NOT commit!) |
