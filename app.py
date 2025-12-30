"""
Gemstone Authentication App - Free Edition
Uses Google Gemini (free), ChromaDB, and Gradio
"""

import os
import warnings
import gradio as gr
from PIL import Image

# Suppress deprecation warnings
warnings.filterwarnings("ignore", message=".*google.generativeai.*")
warnings.filterwarnings("ignore", category=FutureWarning)

import google.generativeai as genai
from dotenv import load_dotenv
from gemstone_knowledge import get_all_knowledge_with_metadata, GEMSTONE_KNOWLEDGE

# Load environment variables
load_dotenv()

# Lazy initialization for ChromaDB (avoids slow startup)
_collection = None
_initialized = False


def get_collection():
    """Lazy load ChromaDB collection with embeddings"""
    global _collection, _initialized
    
    if _collection is not None:
        return _collection
    
    try:
        import chromadb
        from chromadb.utils import embedding_functions
        
        print("📚 Loading embedding model (first time may take a minute)...")
        
        chroma_client = chromadb.Client()
        sentence_transformer_ef = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )
        
        _collection = chroma_client.get_or_create_collection(
            name="gemstone_knowledge",
            embedding_function=sentence_transformer_ef
        )
        
        # Initialize knowledge base if needed
        if _collection.count() == 0:
            texts, metadatas, ids = get_all_knowledge_with_metadata()
            _collection.add(documents=texts, metadatas=metadatas, ids=ids)
            print(f"✅ Loaded {len(texts)} knowledge documents")
        else:
            print(f"✅ Knowledge base ready ({_collection.count()} documents)")
        
        _initialized = True
        return _collection
        
    except Exception as e:
        print(f"⚠️ Could not initialize vector database: {e}")
        return None


def initialize_knowledge_base():
    """Initialize knowledge base (lazy - called on first use)"""
    get_collection()


def retrieve_relevant_knowledge(query: str, n_results: int = 3) -> str:
    """Retrieve relevant gemstone knowledge using RAG"""
    collection = get_collection()
    
    if collection is None:
        # Fallback: return static knowledge if vector DB not available
        return _get_fallback_knowledge(query)
    
    try:
        results = collection.query(
            query_texts=[query],
            n_results=n_results
        )
        
        if results and results['documents']:
            knowledge = "\n\n---\n\n".join(results['documents'][0])
            return knowledge
    except Exception as e:
        print(f"RAG query error: {e}")
        return _get_fallback_knowledge(query)
    
    return ""


def _get_fallback_knowledge(query: str) -> str:
    """Fallback knowledge when vector DB is not available"""
    query_lower = query.lower()
    relevant = []
    
    for item in GEMSTONE_KNOWLEDGE:
        if item["gemstone"].lower() in query_lower or item["gemstone"] == "General":
            relevant.append(item["content"])
    
    return "\n\n---\n\n".join(relevant[:3]) if relevant else ""


def analyze_gemstone(image: Image.Image, gemstone_type: str = "Unknown") -> dict:
    """
    Analyze a gemstone image using Gemini Vision + RAG
    """
    # Check for API key
    api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not api_key:
        return {
            "error": True,
            "message": "⚠️ Please set your GOOGLE_API_KEY in the .env file. Get a free key at: https://aistudio.google.com/apikey"
        }
    
    # Configure Gemini
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.0-flash')  # Free tier model
    
    # Build RAG query based on what we're looking for
    rag_query = f"How to identify real vs fake {gemstone_type if gemstone_type != 'Unknown' else 'gemstone'}"
    relevant_knowledge = retrieve_relevant_knowledge(rag_query)
    
    # Build the analysis prompt
    prompt = f"""You are an expert gemologist analyzing a gemstone image. 

EXPERT KNOWLEDGE BASE (use this to inform your analysis):
{relevant_knowledge}

ANALYSIS TASK:
Please analyze this gemstone image and provide:

1. **MATERIAL IDENTIFICATION**: What type of gemstone/material does this appear to be?
   - Identify the specific type (diamond, ruby, emerald, sapphire, amethyst, etc.)
   - Note the color, clarity, and visible characteristics

2. **AUTHENTICITY ASSESSMENT**: Does this appear to be REAL or FAKE?
   - Rate confidence: High / Medium / Low
   - List specific visual indicators you observed
   - Note any red flags or positive signs

3. **DETAILED OBSERVATIONS**:
   - Inclusions visible (type and pattern)
   - Color distribution (even/zoned)
   - Brilliance and light performance
   - Surface characteristics
   - Cut quality observations

4. **RECOMMENDATION**:
   - Your verdict on authenticity
   - Suggested next steps for verification
   - Any caveats about visual-only analysis

Be specific about what visual features led to your conclusions. If you cannot determine authenticity with confidence, explain why.

{"The user believes this is a " + gemstone_type + ". Please specifically evaluate if this matches " + gemstone_type + " characteristics." if gemstone_type != "Unknown" else ""}
"""

    import time
    
    # Retry logic for rate limits
    max_retries = 3
    for attempt in range(max_retries):
        try:
            # Send image to Gemini for analysis
            response = model.generate_content([prompt, image])
            analysis = response.text
            
            return {
                "error": False,
                "analysis": analysis,
                "knowledge_used": relevant_knowledge
            }
            
        except Exception as e:
            error_msg = str(e).lower()
            
            # If rate limited, wait and retry
            if "rate" in error_msg or "quota" in error_msg or "429" in error_msg:
                if attempt < max_retries - 1:
                    wait_time = (attempt + 1) * 15  # 15, 30, 45 seconds
                    print(f"⏳ Rate limited. Waiting {wait_time}s before retry...")
                    time.sleep(wait_time)
                    continue
                else:
                    return {
                        "error": True,
                        "message": "⏳ API rate limit reached. Please wait 1-2 minutes and try again."
                    }
            
            return {
                "error": True,
                "message": f"Analysis failed: {str(e)}"
            }
    
    return {"error": True, "message": "Analysis failed after retries"}


def create_interface():
    """Create the Gradio web interface"""
    
    # Custom CSS for beautiful UI
    custom_css = """
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Source+Sans+Pro:wght@300;400;600&display=swap');
    
    .gradio-container {
        font-family: 'Source Sans Pro', sans-serif !important;
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%) !important;
        min-height: 100vh;
    }
    
    .main-title {
        font-family: 'Playfair Display', serif !important;
        background: linear-gradient(90deg, #e94560, #ff6b6b, #feca57, #48dbfb, #ff9ff3);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-size: 3rem !important;
        font-weight: 700 !important;
        text-align: center;
        margin-bottom: 0.5rem !important;
        text-shadow: 0 0 30px rgba(233, 69, 96, 0.3);
    }
    
    .subtitle {
        color: #a0a0a0 !important;
        text-align: center;
        font-size: 1.1rem !important;
        margin-bottom: 2rem !important;
        font-weight: 300;
    }
    
    .gr-button-primary {
        background: linear-gradient(135deg, #e94560 0%, #ff6b6b 100%) !important;
        border: none !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        padding: 12px 30px !important;
        border-radius: 25px !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 15px rgba(233, 69, 96, 0.4) !important;
    }
    
    .gr-button-primary:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(233, 69, 96, 0.6) !important;
    }
    
    .gr-panel {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 15px !important;
        backdrop-filter: blur(10px) !important;
    }
    
    .gr-box {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.08) !important;
        border-radius: 12px !important;
    }
    
    .gr-input, .gr-dropdown {
        background: rgba(255, 255, 255, 0.08) !important;
        border: 1px solid rgba(255, 255, 255, 0.15) !important;
        border-radius: 10px !important;
        color: #fff !important;
    }
    
    .output-text {
        background: rgba(0, 0, 0, 0.3) !important;
        border-radius: 12px !important;
        padding: 20px !important;
        color: #e0e0e0 !important;
        font-size: 1rem !important;
        line-height: 1.7 !important;
    }
    
    .gem-icon {
        font-size: 4rem;
        text-align: center;
        margin: 1rem 0;
    }
    
    footer {
        color: #666 !important;
        text-align: center;
        margin-top: 2rem;
    }
    """
    
    with gr.Blocks(css=custom_css, title="💎 GemCheck AI") as app:
        gr.HTML("""
            <div class="gem-icon">💎</div>
            <h1 class="main-title">GemCheck AI</h1>
            <p class="subtitle">AI-Powered Gemstone Authentication • Real vs Fake Detection</p>
        """)
        
        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("### 📸 Upload Gemstone Image")
                image_input = gr.Image(
                    type="pil",
                    label="Upload Image",
                    height=350
                )
                
                gemstone_type = gr.Dropdown(
                    choices=[
                        "Unknown",
                        "Diamond",
                        "Ruby",
                        "Emerald",
                        "Sapphire",
                        "Amethyst",
                        "Opal",
                        "Pearl",
                        "Topaz",
                        "Aquamarine",
                        "Garnet",
                        "Tourmaline",
                        "Other"
                    ],
                    value="Unknown",
                    label="🔍 What type of gemstone? (Optional)",
                    info="Select if known - helps improve accuracy"
                )
                
                analyze_btn = gr.Button(
                    "✨ Analyze Gemstone",
                    variant="primary",
                    size="lg"
                )
            
            with gr.Column(scale=1):
                gr.Markdown("### 📋 Analysis Results")
                output = gr.Markdown(
                    value="*Upload an image and click 'Analyze Gemstone' to begin...*",
                    elem_classes=["output-text"]
                )
        
        # Hidden component for knowledge display
        with gr.Accordion("📚 Knowledge Base Used (RAG)", open=False):
            knowledge_display = gr.Markdown(
                value="*Knowledge sources will appear here after analysis...*"
            )
        
        gr.Markdown("""
        ---
        ### ⚠️ Important Disclaimer
        
        This tool provides **visual analysis only** and should be used as a **preliminary screening tool**.
        Professional gemstone authentication requires:
        - Physical testing (hardness, specific gravity, refractive index)
        - Gemological equipment (microscope, spectroscope, refractometer)  
        - Certified gemologist examination
        
        **Do not make purchasing decisions based solely on this analysis.**
        
        ---
        
        ### 🚀 Getting Started
        
        1. Get a **free** Google Gemini API key: [makersuite.google.com](https://makersuite.google.com/app/apikey)
        2. Create a `.env` file with: `GOOGLE_API_KEY=your_key_here`
        3. Upload a clear, well-lit gemstone photo
        4. Click Analyze!
        """)
        
        def process_image(image, gem_type):
            if image is None:
                return "❌ Please upload an image first.", ""
            
            result = analyze_gemstone(image, gem_type)
            
            if result.get("error"):
                return f"❌ {result.get('message', 'Unknown error')}", ""
            
            analysis = result.get("analysis", "No analysis available")
            knowledge = result.get("knowledge_used", "No knowledge retrieved")
            
            return analysis, f"**Retrieved Knowledge:**\n\n{knowledge}"
        
        analyze_btn.click(
            fn=process_image,
            inputs=[image_input, gemstone_type],
            outputs=[output, knowledge_display]
        )
    
    return app


def main():
    """Main entry point"""
    print("\n" + "="*50)
    print("💎 GemCheck AI - Gemstone Authentication")
    print("="*50)
    print("\n📋 Setup Instructions:")
    print("1. Get a FREE Google Gemini API key:")
    print("   https://aistudio.google.com/apikey")
    print("\n2. Create a .env file with:")
    print("   GOOGLE_API_KEY=your_key_here")
    print("\n3. The app will open in your browser!")
    print("\n📝 Note: First analysis may take longer")
    print("   (embedding model loads on first use)")
    print("="*50 + "\n")
    
    # Create and launch the app (knowledge base loads lazily)
    app = create_interface()
    
    # Try local first, fall back to share if localhost not accessible
    try:
        app.launch(share=False)
    except ValueError:
        print("ℹ️  Localhost not accessible, creating shareable link...")
        app.launch(share=True)


if __name__ == "__main__":
    main()

