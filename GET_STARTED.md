# 🚀 Get Started with NPA AI Chatbot

Welcome! This guide will help you get the NPA AI Chatbot running in minutes.

## 📋 What You Need

- ✅ Windows PC (PowerShell)
- ✅ Python 3.9 or higher ([Download](https://www.python.org/downloads/))
- ✅ Node.js 16 or higher ([Download](https://nodejs.org/))
- ✅ OpenAI API Key ([Get one here](https://platform.openai.com/api-keys))
- ✅ Text editor (VS Code, Notepad++, etc.)

## ⚡ Quick Start (5 Steps)

### Step 1: Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Copy the key (starts with `sk-...`)
5. Keep it safe - you'll need it in Step 2

### Step 2: Configure the Backend

1. Open PowerShell and navigate to the project:
   ```powershell
   cd c:\Users\dell\Music\npademo\backend
   ```

2. Create your environment file:
   ```powershell
   copy .env.example .env
   ```

3. Open `.env` in a text editor and add your OpenAI key:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```
   Save and close the file.

### Step 3: Install Everything

Run these commands one by one:

```powershell
# Backend
cd c:\Users\dell\Music\npademo\backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Initialize knowledge base
python ingestion/crawler.py
python ingestion/vectorize.py

# ERP Mock
cd ..\erp-mock
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Frontend
cd ..\frontend
npm install
```

**This will take 5-10 minutes.** ☕ Grab a coffee!

### Step 4: Start the Application

From the project root, run:

```powershell
cd c:\Users\dell\Music\npademo
.\start.ps1
```

This will open 3 windows:
- 🔵 Backend (Port 8000)
- 🟢 ERP Mock (Port 5001)
- 🟣 Frontend (Port 3000)

### Step 5: Test It!

1. Open your browser to: **http://localhost:3000**
2. Click the chat icon in the bottom-right corner
3. Try asking: **"What is NPA?"**
4. Try: **"I want to apply for a permit"**

🎉 **Congratulations! Your chatbot is running!**

## 🧪 Test These Features

### General Questions
- "What is the Nigerian Ports Authority?"
- "Tell me about port services"
- "How can I contact NPA?"
- "What are the major ports in Nigeria?"

### Permit Application
1. Say: "I want to apply for a port permit"
2. Follow the bot's prompts
3. Provide all requested information
4. Get your application ID!

### Check Your Application
After submitting, visit: http://localhost:5001/api/permit/list

You'll see your application in the ERP system!

## 📱 WhatsApp Integration (Optional)

To enable WhatsApp:

1. Sign up for Twilio: https://www.twilio.com/try-twilio
2. Get WhatsApp Sandbox access
3. Add credentials to `backend/.env`:
   ```
   TWILIO_ACCOUNT_SID=your-sid
   TWILIO_AUTH_TOKEN=your-token
   TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
   ```
4. Configure webhook in Twilio Console

For local testing, use [ngrok](https://ngrok.com/) to expose your backend.

## 🔧 Troubleshooting

### "OpenAI API key not found"
**Solution:** Check that `backend/.env` exists and contains your API key with no extra spaces.

### "Vector store not found"
**Solution:** Run the ingestion scripts:
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python ingestion/crawler.py
python ingestion/vectorize.py
```

### "Port already in use"
**Solution:** Another service is using the port. Either:
- Stop the other service
- Change ports in configuration files

### "Cannot connect to backend"
**Solution:** 
- Ensure backend is running (check the backend window)
- Look for error messages in the backend terminal
- Try restarting: Close all windows and run `.\start.ps1` again

### "npm install fails"
**Solution:**
- Make sure Node.js is installed: `node --version`
- Try: `npm cache clean --force` then `npm install` again

### "pip install fails"
**Solution:**
- Make sure Python is installed: `python --version`
- Try: `python -m pip install --upgrade pip`
- Then: `pip install -r requirements.txt` again

## 📚 Next Steps

### Learn More
- Read [README.md](README.md) for project overview
- Check [ARCHITECTURE.md](ARCHITECTURE.md) for technical details
- See [TESTING_GUIDE.md](TESTING_GUIDE.md) for testing procedures

### Customize
- Modify `backend/ingestion/crawler.py` to add more content
- Edit `frontend/src/components/ChatWidget.jsx` to change UI
- Update `backend/app/rag_engine.py` to adjust AI behavior

### Deploy to Production
- Follow [DEPLOYMENT.md](DEPLOYMENT.md) for deployment guides
- Supports: Render, AWS EC2, Railway, Vercel

## 🎯 What You've Built

You now have a fully functional AI chatbot that:

✅ Answers questions about NPA intelligently  
✅ Uses GPT-4 for natural conversations  
✅ Retrieves information from a knowledge base  
✅ Handles permit applications end-to-end  
✅ Integrates with a mock ERP system  
✅ Works on website and WhatsApp  
✅ Is ready for production deployment  

## 💡 Tips

### For Development
- Keep all 3 terminal windows open while developing
- Backend auto-reloads on code changes (with `--reload` flag)
- Frontend hot-reloads automatically
- Check terminal windows for error messages

### For Testing
- Use different browser tabs for multiple sessions
- Check `http://localhost:8000/health` to verify backend
- Monitor ERP submissions at `http://localhost:5001/api/permit/list`

### For Production
- Use environment-specific `.env` files
- Enable HTTPS
- Set up monitoring and logging
- Use managed database (PostgreSQL)
- Consider Pinecone for vector storage

## 🆘 Need Help?

### Check These Resources
1. **Error in terminal?** Read the error message carefully
2. **API not responding?** Check `http://localhost:8000/health`
3. **UI not loading?** Check browser console (F12)
4. **Still stuck?** Review the full [SETUP_GUIDE.md](SETUP_GUIDE.md)

### Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Python not found | Install Python 3.9+ and add to PATH |
| Node not found | Install Node.js 16+ |
| Permission denied | Run PowerShell as Administrator |
| Module not found | Activate venv and reinstall requirements |
| Port in use | Change port or kill existing process |

## 📊 System Check

Before starting, verify:

```powershell
# Check Python
python --version
# Should show: Python 3.9.x or higher

# Check Node
node --version
# Should show: v16.x.x or higher

# Check npm
npm --version
# Should show: 8.x.x or higher

# Check pip
pip --version
# Should show: pip 23.x.x or higher
```

## 🎓 Understanding the System

### Architecture
```
User → Frontend (React) → Backend (FastAPI) → AI (GPT-4)
                              ↓
                         Vector DB (FAISS)
                              ↓
                         ERP Mock (Flask)
```

### Data Flow
1. User sends message
2. Frontend sends to backend API
3. Backend queries vector database for context
4. Backend sends context + message to GPT-4
5. GPT-4 generates response
6. Response sent back to user
7. If workflow triggered, data sent to ERP

### Key Components
- **Frontend:** Beautiful chat interface
- **Backend:** API server with AI logic
- **Vector DB:** Stores knowledge for retrieval
- **ERP Mock:** Simulates enterprise system
- **OpenAI:** Provides AI capabilities

## 🚀 Ready to Launch?

Follow these steps in order:

- [ ] Install Python 3.9+
- [ ] Install Node.js 16+
- [ ] Get OpenAI API key
- [ ] Configure `backend/.env`
- [ ] Install backend dependencies
- [ ] Run data ingestion
- [ ] Install frontend dependencies
- [ ] Install ERP mock dependencies
- [ ] Run `start.ps1`
- [ ] Open http://localhost:3000
- [ ] Test the chatbot
- [ ] Submit a permit application
- [ ] Verify in ERP Mock

## 🎉 Success!

If you can:
- ✅ See the landing page
- ✅ Open the chat widget
- ✅ Get AI responses
- ✅ Complete a permit application
- ✅ See the application in ERP Mock

**You're all set!** The NPA AI Chatbot is fully operational.

---

**Time to complete:** 15-20 minutes  
**Difficulty:** Beginner-friendly  
**Support:** See documentation in project root

Happy chatting! 🤖💬
