# NPA AI Chatbot - Open Source Setup (No API Key Required!)

This guide shows you how to run the chatbot using **100% free, open-source models** - no API keys needed!

## What's Different?

Instead of OpenAI (requires API key), we use:
- **Ollama** - Local LLM (runs on your computer)
- **HuggingFace** - Free embeddings
- **No internet required** for AI after initial setup

## Prerequisites

1. **Python 3.9+** ✓ (Already installed)
2. **Node.js 16+** ✓ (Already installed)
3. **Ollama** - Download from https://ollama.com

## Step 1: Install Ollama

### Download and Install

1. Go to: **https://ollama.com/download**
2. Download Ollama for Windows
3. Run the installer
4. Ollama will start automatically

### Download AI Model

Open Command Prompt and run:

```bash
ollama pull llama3.2
```

This downloads a 2GB AI model (one-time download).

**Alternative models you can use:**
- `ollama pull mistral` - Faster, smaller
- `ollama pull phi3` - Very fast, good for testing
- `ollama pull llama3.2` - Best quality (recommended)

### Verify Ollama is Running

```bash
ollama list
```

You should see your downloaded model.

## Step 2: Install Open Source Dependencies

```bash
cd c:\Users\dell\Music\npademo\backend
venv\Scripts\python.exe -m pip install sentence-transformers ollama
```

This installs:
- `sentence-transformers` - For local embeddings
- `ollama` - To connect to Ollama

## Step 3: Build Vector Database (Open Source)

```bash
cd c:\Users\dell\Music\npademo\backend
venv\Scripts\python.exe ingestion\vectorize_opensource.py
```

This will:
- Download HuggingFace embedding model (~90MB, one-time)
- Create vector database
- Takes 2-3 minutes

## Step 4: Update Configuration

The `.env` file doesn't need an OpenAI key anymore!

Edit `backend\.env`:

```env
# No OpenAI key needed!
USE_OPENSOURCE=true
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
```

## Step 5: Run the Application

### Option 1: Use the Batch File

I'll create a special batch file for you:

```batch
run_app_opensource.bat
```

Just double-click it!

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\python.exe -m uvicorn app.main_opensource:app --reload
```

**Terminal 2 - ERP Mock:**
```bash
cd erp-mock
venv\Scripts\python.exe app.py
```

**Terminal 3 - Frontend:**
```bash
cd frontend
npm run dev
```

## Step 6: Test It!

1. Open: http://localhost:3000
2. Click the chat icon
3. Ask: "What is NPA?"

The response will come from your local AI model!

## Advantages of Open Source Setup

✅ **No API costs** - Completely free
✅ **Privacy** - All data stays on your computer
✅ **No internet needed** - After initial setup
✅ **Unlimited usage** - No rate limits
✅ **Full control** - Customize the AI model

## Disadvantages

⚠️ **Slower responses** - 5-10 seconds vs 1-2 seconds
⚠️ **Requires good CPU** - Works better with 8GB+ RAM
⚠️ **Initial downloads** - ~2.5GB total (one-time)
⚠️ **Quality** - Slightly lower than GPT-4

## System Requirements

**Minimum:**
- CPU: 4 cores
- RAM: 8GB
- Disk: 5GB free space

**Recommended:**
- CPU: 8 cores
- RAM: 16GB
- Disk: 10GB free space

## Troubleshooting

### "Ollama connection failed"

**Solution:** Make sure Ollama is running
```bash
ollama serve
```

### "Model not found"

**Solution:** Download the model
```bash
ollama pull llama3.2
```

### "Out of memory"

**Solution:** Use a smaller model
```bash
ollama pull phi3
```

Then update `.env`:
```env
OLLAMA_MODEL=phi3
```

### Slow responses

**Solution:** 
1. Use a smaller model (phi3)
2. Close other applications
3. Reduce chunk size in config

## Model Comparison

| Model | Size | Speed | Quality | RAM Needed |
|-------|------|-------|---------|------------|
| phi3 | 2.3GB | Fast | Good | 4GB |
| mistral | 4.1GB | Medium | Better | 8GB |
| llama3.2 | 2.0GB | Medium | Best | 8GB |
| llama3.1 | 4.7GB | Slow | Excellent | 16GB |

## Next Steps

1. **Install Ollama** - https://ollama.com/download
2. **Download model** - `ollama pull llama3.2`
3. **Install dependencies** - Run pip install command above
4. **Build vector DB** - Run vectorize_opensource.py
5. **Start app** - Use run_app_opensource.bat

## Cost Comparison

| Setup | Monthly Cost | Response Time | Quality |
|-------|--------------|---------------|---------|
| OpenAI (GPT-4) | $10-50 | 1-2 sec | Excellent |
| Open Source (Ollama) | $0 | 5-10 sec | Good |

## Performance Tips

1. **Use SSD** - Faster model loading
2. **Close other apps** - More RAM for AI
3. **Use smaller models** - For testing
4. **Upgrade RAM** - For better performance

---

**Ready to go?** Follow the steps above and you'll have a completely free, private AI chatbot!

No API keys. No subscriptions. No limits. 🚀
