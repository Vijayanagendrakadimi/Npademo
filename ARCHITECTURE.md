# NPA AI Chatbot - Architecture Documentation

## System Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INTERFACES                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌──────────────────┐              ┌──────────────────┐        │
│  │  Website Chat    │              │    WhatsApp      │        │
│  │   (React UI)     │              │  (Twilio API)    │        │
│  │  Port: 3000      │              │                  │        │
│  └────────┬─────────┘              └────────┬─────────┘        │
│           │                                  │                   │
└───────────┼──────────────────────────────────┼──────────────────┘
            │                                  │
            │         HTTP/REST API            │
            └──────────────┬───────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────────────┐
│                    BACKEND API LAYER                              │
│                    (FastAPI - Port 8000)                          │
├───────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌─────────────┐  ┌──────────────┐  ┌────────────────┐         │
│  │   Chat      │  │  Workflows   │  │   WhatsApp     │         │
│  │  Endpoints  │  │   (Permit)   │  │    Handler     │         │
│  └──────┬──────┘  └──────┬───────┘  └────────┬───────┘         │
│         │                │                     │                  │
│         └────────────────┼─────────────────────┘                 │
│                          │                                        │
│                ┌─────────▼──────────┐                            │
│                │  Session Manager   │                            │
│                │  (In-Memory Store) │                            │
│                └─────────┬──────────┘                            │
│                          │                                        │
│                ┌─────────▼──────────┐                            │
│                │    RAG Engine      │                            │
│                │  (LangChain Core)  │                            │
│                └─────────┬──────────┘                            │
│                          │                                        │
└──────────────────────────┼───────────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
┌───────▼────────┐  ┌──────▼───────┐  ┌──────▼──────┐
│   OpenAI API   │  │  Vector DB   │  │  ERP Mock   │
│   (GPT-4 +     │  │   (FAISS)    │  │   (Flask)   │
│   Embeddings)  │  │              │  │  Port: 5001 │
└────────────────┘  └──────────────┘  └─────────────┘
```

## Component Details

### 1. Frontend Layer

#### Website Chat Widget (React)
- **Technology:** React 18.2 + Vite + Tailwind CSS
- **Port:** 3000
- **Responsibilities:**
  - Render chat interface
  - Handle user input
  - Display AI responses
  - Manage UI state
  - Show loading indicators

**Key Files:**
- `frontend/src/components/ChatWidget.jsx` - Main chat component
- `frontend/src/components/LandingPage.jsx` - Landing page
- `frontend/src/App.jsx` - Root component

#### WhatsApp Interface (Twilio)
- **Technology:** Twilio WhatsApp API
- **Integration:** Webhook to backend
- **Responsibilities:**
  - Receive WhatsApp messages
  - Send responses via Twilio
  - Format messages for mobile

**Key Files:**
- `backend/app/whatsapp.py` - Webhook handler

### 2. Backend API Layer

#### FastAPI Application
- **Technology:** FastAPI 0.109.0 + Python 3.9+
- **Port:** 8000
- **Architecture Pattern:** Modular, service-oriented

**Core Modules:**

##### Chat Module (`app/chat.py`)
```python
Endpoints:
- POST /api/chat - Send message, get response
- GET /api/chat/history/{session_id} - Retrieve history
- DELETE /api/chat/session/{session_id} - Clear session

Responsibilities:
- Route chat requests
- Detect workflow triggers
- Coordinate with RAG engine
- Manage conversation flow
```

##### Workflows Module (`app/workflows.py`)
```python
Endpoints:
- POST /api/workflow/permit - Submit permit application
- GET /api/workflow/permit/status/{id} - Check status
- POST /api/workflow/permit/collect - Collect individual fields

Responsibilities:
- Handle permit application workflow
- Validate application data
- Submit to ERP
- Track workflow state
```

##### WhatsApp Module (`app/whatsapp.py`)
```python
Endpoints:
- POST /api/whatsapp/webhook - Twilio webhook
- POST /api/whatsapp/send - Send proactive message
- GET /api/whatsapp/status - Check integration status

Responsibilities:
- Process incoming WhatsApp messages
- Format responses for WhatsApp
- Handle Twilio API communication
```

##### RAG Engine (`app/rag_engine.py`)
```python
Class: RAGEngine

Methods:
- generate_response() - Main AI response generation
- _load_vector_store() - Initialize vector DB
- _build_context_string() - Format retrieved context
- _get_fallback_response() - Error handling

Responsibilities:
- Query vector database
- Build context for LLM
- Generate AI responses
- Handle errors gracefully
```

##### Session Manager (`app/session_manager.py`)
```python
Class: SessionManager

Methods:
- get_session() - Get or create session
- add_message() - Add message to history
- update_workflow_state() - Update workflow data
- clear_session() - Remove session

Responsibilities:
- Manage conversation sessions
- Store message history
- Track workflow state
- Clean expired sessions
```

### 3. AI/ML Layer

#### OpenAI Integration
```
Components:
1. GPT-4 (Chat Completion)
   - Model: gpt-4-turbo-preview
   - Temperature: 0.7
   - Max tokens: Dynamic

2. Text Embeddings
   - Model: text-embedding-3-small
   - Dimension: 1536
   - Use: Vector search
```

#### Vector Database (FAISS)
```
Configuration:
- Type: FAISS (Facebook AI Similarity Search)
- Index Type: Flat (for MVP, can upgrade to IVF)
- Storage: Local file system
- Location: backend/data/faiss_index/

Operations:
- Similarity search with scores
- Top-K retrieval (K=3 default)
- Metadata filtering
```

### 4. Data Ingestion Pipeline

#### Web Crawler (`ingestion/crawler.py`)
```python
Class: NPAWebCrawler

Process:
1. Start from base URL
2. Extract text content
3. Follow internal links
4. Respect robots.txt
5. Save to JSON

Output: data/scraped_data.json
```

#### Vectorization (`ingestion/vectorize.py`)
```python
Class: VectorDBBuilder

Process:
1. Load scraped JSON
2. Create LangChain documents
3. Split into chunks (1000 chars, 200 overlap)
4. Generate embeddings
5. Build FAISS index
6. Save to disk

Output: data/faiss_index/
```

### 5. External Integrations

#### ERP Mock API (Flask)
- **Technology:** Flask 3.0
- **Port:** 5001
- **Storage:** JSON file (data/applications.json)

**Endpoints:**
```
POST /api/permit
- Receive permit application
- Generate application ID
- Store in database
- Return confirmation

GET /api/permit/status/{id}
- Query application status
- Return current state

GET /api/permit/list
- List all applications (admin)
```

## Data Flow Diagrams

### Chat Message Flow

```
User Input
    │
    ▼
Frontend (React)
    │
    │ HTTP POST /api/chat
    │ { message, session_id }
    ▼
Backend API (FastAPI)
    │
    ├─► Session Manager
    │   └─► Get/Create Session
    │
    ├─► RAG Engine
    │   ├─► Vector DB Query
    │   │   └─► Retrieve relevant docs
    │   │
    │   └─► OpenAI GPT-4
    │       └─► Generate response
    │
    └─► Response
        │
        ▼
Frontend (React)
    │
    ▼
Display to User
```

### Permit Application Flow

```
User: "I want to apply for a permit"
    │
    ▼
Workflow Detected
    │
    ▼
Bot: "What is your name?"
    │
    ▼
User: "John Doe"
    │
    ▼
Session State Updated
{ workflow: "permit", data: { name: "John Doe" } }
    │
    ▼
Bot: "What is your company?"
    │
    ▼
... (collect all fields) ...
    │
    ▼
All Fields Collected
    │
    ▼
POST /api/workflow/permit
    │
    ▼
Validate Data
    │
    ▼
POST to ERP Mock
    │
    ▼
ERP Stores Application
    │
    ▼
Return Application ID
    │
    ▼
Bot: "Application NPA-20240115-ABC123 submitted!"
```

### WhatsApp Message Flow

```
User sends WhatsApp message
    │
    ▼
Twilio receives message
    │
    ▼
Twilio webhook: POST /api/whatsapp/webhook
    │
    ▼
Backend extracts message
    │
    ▼
Use phone number as session_id
    │
    ▼
Process through RAG Engine
    │
    ▼
Generate response
    │
    ▼
Return TwiML response
    │
    ▼
Twilio sends to user
```

## Database Schema

### Session Data (In-Memory)
```python
{
  "session_id": "uuid-string",
  "messages": [
    {
      "role": "user|assistant",
      "content": "message text",
      "timestamp": "ISO-8601"
    }
  ],
  "workflow_state": {
    "workflow_type": "permit_application",
    "status": "collecting|completed|submitted",
    "application": { ... }
  },
  "created_at": "ISO-8601",
  "updated_at": "ISO-8601"
}
```

### Permit Application (ERP Mock)
```json
{
  "application_id": "NPA-20240115-ABC123",
  "applicant_name": "string",
  "company_name": "string",
  "email": "string",
  "phone": "string",
  "cargo_type": "string",
  "vessel_name": "string",
  "expected_arrival_date": "YYYY-MM-DD",
  "port_location": "string",
  "additional_info": "string",
  "submitted_at": "ISO-8601",
  "received_at": "ISO-8601",
  "erp_status": "received",
  "processing_status": "pending_review"
}
```

### Vector Store Metadata
```python
{
  "source": "https://nigerianports.gov.ng/page",
  "title": "Page Title",
  "crawled_at": "ISO-8601",
  "chunk_index": 0
}
```

## Security Architecture

### Authentication & Authorization
```
Current (MVP):
- API key for ERP integration
- No user authentication

Production Recommendations:
- JWT tokens for API access
- OAuth2 for user login
- Role-based access control (RBAC)
- API rate limiting
```

### Data Protection
```
Current:
- Environment variables for secrets
- HTTPS in production (via deployment)
- Input validation with Pydantic

Production Recommendations:
- Encrypt sensitive data at rest
- Use secrets manager (AWS Secrets Manager, etc.)
- Implement data retention policies
- GDPR compliance measures
```

## Scalability Considerations

### Horizontal Scaling
```
Current: Single instance

Scale to:
┌─────────────┐
│ Load        │
│ Balancer    │
└──────┬──────┘
       │
   ┌───┴───┬───────┬───────┐
   │       │       │       │
┌──▼──┐ ┌──▼──┐ ┌──▼──┐ ┌──▼──┐
│API 1│ │API 2│ │API 3│ │API 4│
└─────┘ └─────┘ └─────┘ └─────┘
```

### Caching Strategy
```
Add Redis:
- Session storage (replace in-memory)
- Response caching
- Rate limiting counters
- Workflow state persistence
```

### Database Optimization
```
Current: SQLite (dev)

Production:
- PostgreSQL with connection pooling
- Read replicas for scaling
- Indexed queries
- Partitioning for large tables
```

## Monitoring & Observability

### Logging
```
Levels:
- ERROR: Critical issues
- WARNING: Potential problems
- INFO: Important events
- DEBUG: Detailed information

Destinations:
- Console (development)
- File rotation (production)
- Centralized logging (ELK, CloudWatch)
```

### Metrics
```
Track:
- Request rate (requests/second)
- Response time (p50, p95, p99)
- Error rate (%)
- Active sessions
- OpenAI API usage
- Vector search latency
```

### Health Checks
```
Endpoints:
- GET /health - Overall system health
- GET /health/db - Database connectivity
- GET /health/ai - OpenAI API status
- GET /health/vector - Vector DB status
```

## Deployment Architecture

### Development
```
Local Machine:
- Backend: localhost:8000
- Frontend: localhost:3000
- ERP Mock: localhost:5001
- Vector DB: Local FAISS
```

### Production (Render)
```
┌──────────────────────────────────────┐
│         Render Platform              │
├──────────────────────────────────────┤
│                                      │
│  ┌────────────────────────────────┐ │
│  │  Backend Web Service           │ │
│  │  - Auto-deploy from GitHub     │ │
│  │  - Environment variables       │ │
│  │  - Auto-scaling                │ │
│  └────────────────────────────────┘ │
│                                      │
│  ┌────────────────────────────────┐ │
│  │  PostgreSQL Database           │ │
│  │  - Managed service             │ │
│  │  - Automatic backups           │ │
│  └────────────────────────────────┘ │
│                                      │
└──────────────────────────────────────┘

┌──────────────────────────────────────┐
│         Vercel Platform              │
├──────────────────────────────────────┤
│  Frontend (Static Site)              │
│  - CDN distribution                  │
│  - Automatic HTTPS                   │
└──────────────────────────────────────┘
```

## Technology Stack Summary

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| Frontend | React | 18.2 | UI framework |
| Frontend | Vite | 5.0 | Build tool |
| Frontend | Tailwind CSS | 3.4 | Styling |
| Backend | FastAPI | 0.109 | API framework |
| Backend | Python | 3.9+ | Language |
| AI/ML | OpenAI GPT-4 | Latest | LLM |
| AI/ML | LangChain | 0.1.4 | AI orchestration |
| Vector DB | FAISS | 1.7.4 | Similarity search |
| Integration | Twilio | 8.11 | WhatsApp API |
| ERP Mock | Flask | 3.0 | Mock API |
| Database | SQLite/PostgreSQL | - | Data storage |

## Performance Benchmarks

### Target Metrics (MVP)
- **Response Time:** < 3 seconds (average)
- **Throughput:** 50+ concurrent users
- **Uptime:** 99.9%
- **Error Rate:** < 1%

### Optimization Opportunities
1. **Caching:** Redis for frequent queries
2. **CDN:** Static asset delivery
3. **Database:** Connection pooling
4. **Vector Search:** Upgrade to IVF index
5. **API:** Request batching

---

This architecture is designed for:
- ✅ **Rapid development** - Quick MVP delivery
- ✅ **Easy maintenance** - Clear separation of concerns
- ✅ **Scalability** - Can grow with demand
- ✅ **Reliability** - Fault-tolerant design
- ✅ **Extensibility** - Easy to add features

For implementation details, see the code in respective directories.
