---
title: GemCheck AI
emoji: 💎
colorFrom: purple
colorTo: pink
sdk: gradio
sdk_version: 4.19.2
app_file: app.py
pinned: false
---

# 💎 GemCheck AI - Gemstone Authentication

AI-powered gemstone authentication using **Vision AI + RAG + Vector Database**.

Analyzes images to determine:
- ✅ Real or Fake gemstone
- 💎 Material identification  
- 🔍 Detailed visual analysis

## 🆓 100% Free Stack

| Component | Technology | Cost |
|-----------|------------|------|
| Vision AI | Google Gemini Flash | Free |
| Vector DB | ChromaDB | Free (local) |
| Embeddings | Sentence Transformers | Free (local) |
| UI | Gradio | Free |

## 🚀 Quick Start (Local)

### 1. Get Free API Key
Visit [Google AI Studio](https://aistudio.google.com/apikey) and create a free API key.

### 2. Setup Environment

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure API Key

Create a `.env` file:
```
GOOGLE_API_KEY=your_key_here
```

### 4. Run the App

```bash
python app.py
```

Opens at `http://localhost:7860`

## 📸 How to Use

1. **Upload** a clear, well-lit photo of your gemstone
2. **Select** the gemstone type (optional)
3. **Click** "Analyze Gemstone"
4. **Review** the detailed analysis

## ⚠️ Disclaimer

This tool provides **visual analysis only** and should be used as a **preliminary screening tool**.

Professional authentication requires:
- Physical testing (hardness, specific gravity)
- Gemological equipment
- Certified gemologist examination

**Do not make purchasing decisions based solely on this analysis.**

---

Made with 💎 using Google Gemini, ChromaDB, and Gradio
