# Quick Start Guide - NPA AI Chatbot

Get up and running in 10 minutes!

## Prerequisites

- Python 3.9+ installed
- Node.js 16+ installed
- OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))

## Step 1: Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-...`)

## Step 2: Configure Backend

1. Navigate to backend folder:
```powershell
cd backend
```

2. Copy the example environment file:
```powershell
copy .env.example .env
```

3. Open `.env` in a text editor and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

## Step 3: Install Dependencies

### Backend
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### ERP Mock
```powershell
cd ..\erp-mock
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Frontend
```powershell
cd ..\frontend
npm install
```

## Step 4: Initialize Knowledge Base

```powershell
cd ..\backend
.\venv\Scripts\Activate.ps1
python ingestion/crawler.py
python ingestion/vectorize.py
```

You should see: ✅ Vector database built successfully!

## Step 5: Start All Services

### Option A: Automatic (Recommended)

From the project root:
```powershell
.\start.ps1
```

This will open 3 windows for backend, ERP mock, and frontend.

### Option B: Manual

**Terminal 1 - Backend:**
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python -m uvicorn app.main:app --reload
```

**Terminal 2 - ERP Mock:**
```powershell
cd erp-mock
.\venv\Scripts\Activate.ps1
python app.py
```

**Terminal 3 - Frontend:**
```powershell
cd frontend
npm run dev
```

## Step 6: Test the Chatbot

1. Open browser to: **http://localhost:3000**
2. Click the chat icon in the bottom-right
3. Try these questions:
   - "What is NPA?"
   - "I want to apply for a permit"
   - "Tell me about port services"

## Troubleshooting

### "OpenAI API key not found"
- Check that `.env` file exists in `backend` folder
- Verify your API key is correct (no extra spaces)

### "Vector store not found"
- Run: `python ingestion/crawler.py` then `python ingestion/vectorize.py`

### "Cannot connect to backend"
- Ensure backend is running on port 8000
- Check for error messages in backend terminal

### Port already in use
- Kill the process or change ports in configuration files

## What's Next?

- Read the full [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed information
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment
- Explore the code and customize for your needs

## Need Help?

Check the logs in each terminal window for error messages.

## Success Checklist

- [ ] Backend running (http://localhost:8000/health shows "healthy")
- [ ] ERP Mock running (http://localhost:5001 shows service info)
- [ ] Frontend running (http://localhost:3000 shows landing page)
- [ ] Chat widget appears and responds to messages
- [ ] Can complete permit application workflow

🎉 Congratulations! Your NPA AI Chatbot is running!
