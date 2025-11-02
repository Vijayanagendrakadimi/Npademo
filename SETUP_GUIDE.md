# NPA AI Chatbot - Complete Setup Guide

This guide will walk you through setting up and running the NPA AI Chatbot MVP.

## Prerequisites

Before you begin, ensure you have:

- **Python 3.9+** installed
- **Node.js 16+** and npm installed
- **OpenAI API Key** (get from https://platform.openai.com/api-keys)
- **Twilio Account** (optional, for WhatsApp - get from https://www.twilio.com)

## Step 1: Clone and Navigate

```bash
cd c:\Users\dell\Music\npademo
```

## Step 2: Backend Setup

### 2.1 Create Virtual Environment

```bash
cd backend
python -m venv venv
```

### 2.2 Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
venv\Scripts\activate.bat
```

### 2.3 Install Dependencies

```bash
pip install -r requirements.txt
```

### 2.4 Configure Environment Variables

Create a `.env` file in the `backend` directory:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
OPENAI_API_KEY=sk-your-actual-openai-api-key-here
USE_FAISS=true
FAISS_INDEX_PATH=./data/faiss_index

# Optional: Twilio for WhatsApp
TWILIO_ACCOUNT_SID=your-twilio-sid
TWILIO_AUTH_TOKEN=your-twilio-token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

### 2.5 Run Data Ingestion

This creates the knowledge base and vector database:

```bash
# Create sample NPA knowledge base
python ingestion/crawler.py

# Build vector database
python ingestion/vectorize.py
```

You should see output like:
```
Created sample knowledge base with 4 pages
Building FAISS index...
✅ Vector database built successfully!
```

### 2.6 Start Backend Server

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be running at: http://localhost:8000

Test it: http://localhost:8000/health

## Step 3: ERP Mock API Setup

Open a **new terminal** window:

### 3.1 Navigate and Create Environment

```bash
cd c:\Users\dell\Music\npademo\erp-mock
python -m venv venv
```

### 3.2 Activate and Install

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3.3 Start ERP Mock

```bash
python app.py
```

ERP Mock will be running at: http://localhost:5001

## Step 4: Frontend Setup

Open a **new terminal** window:

### 4.1 Navigate to Frontend

```bash
cd c:\Users\dell\Music\npademo\frontend
```

### 4.2 Install Dependencies

```bash
npm install
```

### 4.3 Start Development Server

```bash
npm run dev
```

Frontend will be running at: http://localhost:3000

## Step 5: Test the Application

### 5.1 Open Browser

Navigate to: http://localhost:3000

You should see:
- Beautiful landing page with NPA branding
- Chat widget button in bottom-right corner

### 5.2 Test Chat

Click the chat button and try these queries:

1. **General Information:**
   - "What is NPA?"
   - "Tell me about Nigerian ports"
   - "What services does NPA provide?"

2. **Permit Application:**
   - "I want to apply for a port permit"
   - Follow the chatbot's prompts to fill in the form

3. **Specific Questions:**
   - "How do I handle cargo?"
   - "What are the port locations?"
   - "How can I contact NPA?"

### 5.3 Verify ERP Integration

After submitting a permit application:

1. Check ERP Mock API: http://localhost:5001/api/permit/list
2. You should see your submitted application

## Step 6: WhatsApp Integration (Optional)

### 6.1 Set Up Twilio Sandbox

1. Go to https://console.twilio.com/us1/develop/sms/try-it-out/whatsapp-learn
2. Follow instructions to join the sandbox
3. Send the join code to the Twilio WhatsApp number

### 6.2 Configure Webhook

In Twilio Console:
1. Go to WhatsApp Sandbox Settings
2. Set webhook URL to: `http://your-server-url:8000/api/whatsapp/webhook`
3. For local testing, use ngrok:

```bash
ngrok http 8000
```

Then use the ngrok URL in Twilio webhook settings.

### 6.3 Test WhatsApp

Send a message to your Twilio WhatsApp number:
- "Hello"
- "I need information about port permits"

## Troubleshooting

### Backend Issues

**Error: OpenAI API key not found**
- Ensure `.env` file exists in `backend` directory
- Check that `OPENAI_API_KEY` is set correctly

**Error: Vector store not found**
- Run the ingestion scripts: `python ingestion/crawler.py` then `python ingestion/vectorize.py`

**Error: Port 8000 already in use**
- Change port in `.env`: `APP_PORT=8001`
- Or kill the process using port 8000

### Frontend Issues

**Error: Cannot connect to backend**
- Ensure backend is running on port 8000
- Check browser console for CORS errors
- Verify `vite.config.js` proxy settings

**Blank page**
- Check browser console for errors
- Ensure all npm dependencies are installed: `npm install`

### ERP Mock Issues

**Error: Port 5001 already in use**
- Change port in `erp-mock/app.py`: `app.run(port=5002)`
- Update `backend/.env`: `ERP_API_URL=http://localhost:5002/api/permit`

## API Endpoints Reference

### Backend (Port 8000)

- `GET /` - Health check
- `POST /api/chat` - Send chat message
- `GET /api/chat/history/{session_id}` - Get chat history
- `POST /api/workflow/permit` - Submit permit application
- `POST /api/whatsapp/webhook` - WhatsApp webhook

### ERP Mock (Port 5001)

- `GET /` - Service info
- `POST /api/permit` - Receive permit application
- `GET /api/permit/status/{id}` - Get application status
- `GET /api/permit/list` - List all applications

## Next Steps

### For Development

1. **Add More Knowledge:**
   - Edit `backend/ingestion/crawler.py` to add more sample data
   - Or implement real web crawling
   - Re-run `vectorize.py` to update the knowledge base

2. **Enhance UI:**
   - Customize colors in `frontend/tailwind.config.js`
   - Add more features to `ChatWidget.jsx`

3. **Improve Workflows:**
   - Add more workflow types in `backend/app/workflows.py`
   - Enhance form validation

### For Production

1. **Security:**
   - Use environment-specific `.env` files
   - Implement authentication
   - Add rate limiting

2. **Database:**
   - Replace SQLite with PostgreSQL
   - Use Pinecone for vector storage (cloud)

3. **Deployment:**
   - Deploy backend to Render/AWS
   - Deploy frontend to Vercel/Netlify
   - Set up CI/CD with GitHub Actions

4. **Monitoring:**
   - Add logging and error tracking
   - Implement analytics
   - Set up health checks

## Support

For issues or questions:
- Check the main README.md
- Review error logs in terminal
- Ensure all services are running

## Success Checklist

- [ ] Backend running on port 8000
- [ ] ERP Mock running on port 5001
- [ ] Frontend running on port 3000
- [ ] Can open http://localhost:3000 in browser
- [ ] Chat widget appears and responds
- [ ] Can complete permit application workflow
- [ ] Application appears in ERP Mock API

Congratulations! Your NPA AI Chatbot MVP is now running! 🎉
