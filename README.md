# NPA AI Chatbot MVP

An intelligent chatbot for the Nigerian Ports Authority (NPA) that provides information and handles permit applications via website and WhatsApp.

## Features

- 🤖 **AI-Powered Chat**: GPT-4 based conversational AI with RAG (Retrieval-Augmented Generation)
- 🌐 **Website Integration**: React-based chat widget
- 📱 **WhatsApp Support**: Twilio integration for WhatsApp messaging
- 📋 **Permit Workflow**: Automated permit application form collection
- 🔗 **ERP Integration**: Mock API for data submission
- 🧠 **Knowledge Base**: Ingests and understands NPA website content

## Architecture

```
Website UI (React Chat Widget)
          ↓
Backend API (FastAPI)
          ↓
    ┌─────┼─────┐
    ↓     ↓     ↓
  GPT-4  Vector  ERP
         DB      Mock
    ↓
WhatsApp (Twilio)
```

## Tech Stack

- **Backend**: Python FastAPI
- **Frontend**: React + Tailwind CSS
- **AI Engine**: OpenAI GPT-4 + LangChain
- **Vector DB**: Pinecone / FAISS
- **WhatsApp**: Twilio API
- **Deployment**: Render / AWS EC2

## Project Structure

```
npademo/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── main.py      # Main API entry point
│   │   ├── chat.py      # Chat logic & RAG
│   │   ├── workflows.py # Permit workflow
│   │   ├── whatsapp.py  # WhatsApp integration
│   │   └── config.py    # Configuration
│   ├── ingestion/       # Data crawling & ingestion
│   │   ├── crawler.py   # Website crawler
│   │   └── vectorize.py # Vector DB setup
│   └── requirements.txt
├── frontend/            # React chat widget
│   ├── src/
│   ├── package.json
│   └── ...
├── erp-mock/           # Mock ERP API
│   ├── app.py
│   └── requirements.txt
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.9+
- Node.js 16+
- OpenAI API Key
- Twilio Account (for WhatsApp)
- Pinecone API Key (optional, can use FAISS)

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Set environment variables
cp .env.example .env
# Edit .env with your API keys

# Run ingestion (one-time)
python ingestion/crawler.py
python ingestion/vectorize.py

# Start backend
uvicorn app.main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

### ERP Mock Setup

```bash
cd erp-mock
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Environment Variables

Create a `.env` file in the `backend` directory:

```env
OPENAI_API_KEY=your_openai_api_key
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_ENVIRONMENT=your_pinecone_environment
TWILIO_ACCOUNT_SID=your_twilio_sid
TWILIO_AUTH_TOKEN=your_twilio_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
ERP_API_URL=http://localhost:5001/api/permit
```

## API Endpoints

### Chat API
- `POST /api/chat` - Send message and get AI response
- `GET /api/chat/history/{session_id}` - Get chat history

### Workflow API
- `POST /api/workflow/permit` - Submit permit application

### WhatsApp Webhook
- `POST /api/whatsapp/webhook` - Twilio webhook for incoming messages

## Usage

### Website Chat
1. Open the website with the chat widget
2. Click the chat icon
3. Ask questions about NPA or request permit application

### WhatsApp
1. Send a message to the Twilio WhatsApp number
2. Chat naturally with the bot
3. Say "I want to apply for a permit" to start the workflow

## Deployment

### Using Render

1. Push code to GitHub
2. Create new Web Service on Render
3. Connect GitHub repository
4. Set environment variables
5. Deploy

### Using AWS EC2

1. Launch EC2 instance (Ubuntu 22.04)
2. SSH into instance
3. Clone repository
4. Install dependencies
5. Set up systemd services
6. Configure nginx reverse proxy

## Development Roadmap

### Phase 1 (MVP) ✅
- Website chatbot (English)
- WhatsApp integration
- RAG-powered responses
- Permit workflow
- Mock ERP integration

### Phase 2
- Multilingual support (Yoruba, Hausa, Igbo)
- Live ERP API integration
- Enhanced conversation flows

### Phase 3
- Analytics dashboard
- Admin UI with role-based access
- Performance monitoring

### Phase 4
- Offline ERP sync
- AI-powered reports
- Advanced workflows

### Phase 5
- Voice assistant
- Mobile app integration
- Multi-channel support

## License

Proprietary - Nigerian Ports Authority

## Support

For issues or questions, contact the development team.
