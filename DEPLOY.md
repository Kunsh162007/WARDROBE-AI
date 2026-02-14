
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

## ☁️ Option 3: Professional Hackathon Deployment (No Credit Card)

Follow these steps to get a professional live link for judges without needing a credit card.

### 🚀 Step 1: Deploy to Hugging Face Spaces (Recommended)

Hugging Face is the gold standard for AI hackathons. It's free and doesn't require card details.

1. **Create Account:** Sign up at [huggingface.co](https://huggingface.co/).
2. **New Space:** Click **New** → **Space**.
3. **Configure Space:**
   - **Space Name:** `wardrobe-ai`
   - **SDK:** `Docker` (Blank template)
   - **Public:** Yes
4. **Connect GitHub:**
   - Scroll down to "Connect a repository" or push your code manually.
   - **Easiest:** Use the [GitHub Integration](https://huggingface.co/settings/tokens) to sync your repo.
5. **Add Secrets (API Key):**
   - Go to **Settings** → **Variables and secrets**.
   - Add a Secret: `GEMINI_API_KEY` = `your_actual_key_here`.
6. **Deploy!** Hugging Face will automatically build your Docker image and provide a public URL.

---

### 🛡️ Step 2: The "Judge-Proof" Backup (Local Tunnel)

If cloud deployment fails during the hackathon, use **Zrok**. It allows judges to access the app running **on your laptop** via a secure public link.

1. **Download Zrok:** Get it from [zrok.io](https://zrok.io/).
2. **Enable Zrok:**

   ```bash
   zrok enable <your_token>
   ```

3. **Run your app locally:**

   ```bash
   docker-compose up --build
   ```

4. **Create Tunnel:**
   In a new terminal, run:

   ```bash
   zrok share public http://localhost:7860
   ```

5. **Share Link:** Zrok will give you a link (e.g., `https://xyz.zrok.io`) that you can give to the judges.

---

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
