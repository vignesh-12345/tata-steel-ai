# MINERVA — Streamlit Cloud Deployment Guide

## Quick Deploy (3 steps)

### 1. Push to GitHub
```bash
git init
git add .
git commit -m "MINERVA initial deployment"
git remote add origin https://github.com/YOUR_USERNAME/minerva.git
git push -u origin main
```

### 2. Deploy on Streamlit Cloud
1. Go to https://share.streamlit.io
2. Click **New app**
3. Repository: `YOUR_USERNAME/minerva`
4. Branch: `main`
5. Main file path: `frontend/app.py`
6. Click **Deploy**

### 3. Add API Key (optional — works in demo mode without it)
1. In your app's dashboard → **⋮ menu → Settings → Secrets**
2. Add:
```toml
ANTHROPIC_API_KEY = "sk-ant-your-key-here"
```
3. Click **Save** — app restarts automatically

---

## First Run Behaviour
On cold start, MINERVA **automatically**:
- Generates 90-day synthetic steel plant sensor data (8 equipment)
- Seeds the knowledge base with manuals, SOPs, and failure reports
- Trains anomaly detection and equipment genome models

This takes ~30 seconds on first launch. All subsequent loads are instant.

---

## Local Run
```bash
pip install -r requirements.txt
streamlit run frontend/app.py
```

## Local Run with API Key
```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# Edit secrets.toml and add your key
streamlit run frontend/app.py
```

---

## Troubleshooting

| Error | Fix |
|---|---|
| `no such table: health_scores` | Delete `database/minerva.db` and restart — auto-init will re-run |
| `ModuleNotFoundError: chromadb` | `pip install chromadb>=0.5.0` |
| `ModuleNotFoundError: sentence_transformers` | `pip install sentence-transformers>=2.7.0` |
| App runs in demo mode | Add `ANTHROPIC_API_KEY` to Streamlit secrets |
| Slow first load | Normal — knowledge base is being seeded. Subsequent loads instant. |

---

## Streamlit Cloud Resource Notes
- Free tier: 1 GB RAM — sufficient for MINERVA
- sentence-transformers model downloads on first run (~90 MB)
- ChromaDB uses local disk storage (ephemeral on Streamlit Cloud free tier)
- For persistent storage across restarts: upgrade to Streamlit Cloud Teams or use external vector DB
