# 💎 GemCheck AI - Free Gemstone Authentication

AI-powered gemstone authentication using **Vision AI + RAG + Vector Database**.

Analyzes images to determine:
- ✅ Real or Fake gemstone
- 💎 Material identification  
- 🔍 Detailed visual analysis

## 🆓 100% Free Stack

| Component | Technology | Cost |
|-----------|------------|------|
| Vision AI | Google Gemini Flash | Free (generous limits) |
| Vector DB | ChromaDB | Free (local) |
| Embeddings | Sentence Transformers | Free (local) |
| UI | Gradio | Free |

## 🚀 Quick Start

### 1. Get Free API Key
Visit [Google AI Studio](https://aistudio.google.com/apikey) and create a free API key.

### 2. Setup Environment

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure API Key

```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your API key
GOOGLE_API_KEY=your_key_here
```

### 4. Run the App

```bash
python app.py
```

The app will open in your browser at `http://localhost:7860`

## 📸 How to Use

1. **Upload** a clear, well-lit photo of your gemstone
2. **Select** the gemstone type (optional, but improves accuracy)
3. **Click** "Analyze Gemstone"
4. **Review** the detailed analysis

## 🔬 How It Works

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Upload Image   │────▶│  Gemini Vision   │────▶│  RAG Knowledge  │
│                 │     │  Analysis        │     │  Retrieval      │
└─────────────────┘     └──────────────────┘     └────────┬────────┘
                                                          │
┌─────────────────┐     ┌──────────────────┐              │
│  Real/Fake +    │◀────│  Combined        │◀─────────────┘
│  Material ID    │     │  Analysis        │
└─────────────────┘     └──────────────────┘
```

1. **Image Upload**: Your gemstone photo is sent to Gemini Vision
2. **RAG Retrieval**: Relevant expert knowledge is retrieved from ChromaDB
3. **Combined Analysis**: Gemini analyzes the image using expert knowledge
4. **Results**: You get authenticity assessment + material identification

## 📚 Knowledge Base

The app includes expert knowledge about:
- 💎 Diamond identification & fake detection
- ❤️ Ruby authentication
- 💚 Emerald characteristics
- 💙 Sapphire analysis
- 💜 Amethyst verification
- 🌈 Opal pattern recognition
- ⚪ Pearl authenticity
- General fake detection tips

## ⚠️ Disclaimer

This tool provides **visual analysis only** and should be used as a **preliminary screening tool**.

Professional authentication requires:
- Physical testing (hardness, specific gravity)
- Gemological equipment
- Certified gemologist examination

**Do not make purchasing decisions based solely on this analysis.**

## 🛠️ Troubleshooting

### "API Key not found"
Make sure you:
1. Created a `.env` file (not `.env.example`)
2. Added your key: `GOOGLE_API_KEY=your_key_here`
3. Restarted the app

### "Model not available"
The free tier uses `gemini-1.5-flash`. If you hit rate limits, wait a minute and try again.

### Slow first startup
First run downloads the embedding model (~90MB). Subsequent runs are faster.

## 📝 License

MIT License - Free to use and modify.

---

Made with 💎 using Google Gemini, ChromaDB, and Gradio

