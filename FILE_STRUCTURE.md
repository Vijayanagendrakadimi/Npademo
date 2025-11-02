# NPA AI Chatbot - Complete File Structure

## Project Tree

```
npademo/
│
├── 📄 README.md                    # Main project documentation
├── 📄 QUICK_START.md               # 10-minute setup guide
├── 📄 SETUP_GUIDE.md               # Detailed installation instructions
├── 📄 DEPLOYMENT.md                # Production deployment guides
├── 📄 TESTING_GUIDE.md             # Testing procedures and checklist
├── 📄 PROJECT_SUMMARY.md           # Executive summary and deliverables
├── 📄 ARCHITECTURE.md              # Technical architecture documentation
├── 📄 FILE_STRUCTURE.md            # This file
├── 📄 .gitignore                   # Git ignore rules
├── 🚀 start.ps1                    # Quick start script (Windows)
│
├── 📁 backend/                     # FastAPI Backend Application
│   │
│   ├── 📄 requirements.txt         # Python dependencies
│   ├── 📄 .env.example             # Environment variables template
│   ├── 📄 .env                     # Environment variables (create this)
│   │
│   ├── 📁 app/                     # Main application code
│   │   ├── 📄 __init__.py          # Package initializer
│   │   ├── 📄 main.py              # FastAPI app entry point
│   │   ├── 📄 config.py            # Configuration management
│   │   ├── 📄 models.py            # Pydantic data models
│   │   ├── 📄 chat.py              # Chat endpoints and logic
│   │   ├── 📄 rag_engine.py        # RAG implementation
│   │   ├── 📄 session_manager.py   # Session management
│   │   ├── 📄 workflows.py         # Permit workflow handlers
│   │   └── 📄 whatsapp.py          # WhatsApp integration
│   │
│   ├── 📁 ingestion/               # Data ingestion pipeline
│   │   ├── 📄 __init__.py          # Package initializer
│   │   ├── 📄 crawler.py           # Web scraper for NPA content
│   │   └── 📄 vectorize.py         # Vector database builder
│   │
│   └── 📁 data/                    # Data storage (created at runtime)
│       ├── 📄 scraped_data.json    # Crawled website content
│       ├── 📁 faiss_index/         # FAISS vector database
│       └── 📄 npa_chatbot.db       # SQLite database
│
├── 📁 frontend/                    # React Frontend Application
│   │
│   ├── 📄 package.json             # Node.js dependencies
│   ├── 📄 package-lock.json        # Dependency lock file
│   ├── 📄 vite.config.js           # Vite build configuration
│   ├── 📄 tailwind.config.js       # Tailwind CSS configuration
│   ├── 📄 postcss.config.js        # PostCSS configuration
│   ├── 📄 index.html               # HTML entry point
│   │
│   ├── 📁 src/                     # Source code
│   │   ├── 📄 main.jsx             # React entry point
│   │   ├── 📄 App.jsx              # Root component
│   │   ├── 📄 index.css            # Global styles
│   │   │
│   │   └── 📁 components/          # React components
│   │       ├── 📄 ChatWidget.jsx   # Main chat interface
│   │       └── 📄 LandingPage.jsx  # Landing page component
│   │
│   ├── 📁 public/                  # Static assets
│   │
│   └── 📁 dist/                    # Build output (created by npm run build)
│
└── 📁 erp-mock/                    # Mock ERP API
    │
    ├── 📄 requirements.txt         # Python dependencies
    ├── 📄 app.py                   # Flask application
    │
    └── 📁 data/                    # Application storage (created at runtime)
        └── 📄 applications.json    # Stored permit applications
```

## File Descriptions

### Root Level Files

#### Documentation Files
- **README.md** (4.6 KB)
  - Project overview
  - Features list
  - Quick links to other docs
  - Technology stack

- **QUICK_START.md** (3.1 KB)
  - Fast 10-minute setup
  - Minimal steps to get running
  - Troubleshooting basics

- **SETUP_GUIDE.md** (6.8 KB)
  - Detailed installation instructions
  - Step-by-step for all components
  - Environment configuration
  - Testing procedures

- **DEPLOYMENT.md** (8.5 KB)
  - Production deployment guides
  - Render, AWS, Railway instructions
  - Database migration
  - Security checklist

- **TESTING_GUIDE.md** (9.0 KB)
  - Manual testing procedures
  - Test cases and scenarios
  - Automated testing setup
  - Performance testing

- **PROJECT_SUMMARY.md** (10.5 KB)
  - Executive overview
  - Delivered features
  - Cost analysis
  - Success metrics

- **ARCHITECTURE.md** (17.6 KB)
  - System architecture diagrams
  - Component details
  - Data flow diagrams
  - Technology stack

#### Configuration Files
- **.gitignore** (490 bytes)
  - Git ignore patterns
  - Excludes: venv, node_modules, .env, data files

#### Scripts
- **start.ps1** (2.1 KB)
  - PowerShell quick start script
  - Launches all services in separate windows
  - Windows-specific

### Backend Directory (`backend/`)

#### Root Files
- **requirements.txt**
  ```
  FastAPI, Uvicorn, OpenAI, LangChain,
  Pinecone, FAISS, BeautifulSoup, Twilio,
  SQLAlchemy, Pydantic, etc.
  ```

- **.env.example**
  - Template for environment variables
  - API keys, database URLs, configuration

#### Application Code (`app/`)

- **main.py** (2.8 KB)
  - FastAPI application initialization
  - CORS middleware
  - Router inclusion
  - Health check endpoints
  - Global exception handler

- **config.py** (1.5 KB)
  - Settings class using Pydantic
  - Environment variable loading
  - Configuration validation

- **models.py** (2.7 KB)
  - Pydantic models for request/response
  - ChatRequest, ChatResponse
  - PermitApplication
  - SessionData

- **chat.py** (3.2 KB)
  - POST /api/chat endpoint
  - GET /api/chat/history/{session_id}
  - DELETE /api/chat/session/{session_id}
  - Workflow detection logic

- **rag_engine.py** (4.5 KB)
  - RAGEngine class
  - Vector store loading
  - Context retrieval
  - LLM response generation
  - Fallback handling

- **session_manager.py** (2.1 KB)
  - SessionManager class
  - Session CRUD operations
  - Workflow state management
  - Session cleanup

- **workflows.py** (4.9 KB)
  - POST /api/workflow/permit
  - GET /api/workflow/permit/status/{id}
  - Permit application validation
  - ERP API integration

- **whatsapp.py** (3.1 KB)
  - POST /api/whatsapp/webhook
  - POST /api/whatsapp/send
  - Twilio integration
  - Message formatting

#### Data Ingestion (`ingestion/`)

- **crawler.py** (5.8 KB)
  - NPAWebCrawler class
  - Web scraping logic
  - Sample data generation
  - JSON output

- **vectorize.py** (3.5 KB)
  - VectorDBBuilder class
  - Document chunking
  - Embedding generation
  - FAISS index creation

### Frontend Directory (`frontend/`)

#### Configuration Files
- **package.json**
  - React, Vite, Tailwind CSS
  - Lucide icons, Axios
  - Build scripts

- **vite.config.js**
  - Vite configuration
  - Dev server settings
  - Proxy configuration

- **tailwind.config.js**
  - Tailwind CSS setup
  - Custom colors (NPA blue/green)
  - Content paths

- **postcss.config.js**
  - PostCSS plugins
  - Tailwind and Autoprefixer

- **index.html**
  - HTML entry point
  - Root div
  - Script tag for React

#### Source Code (`src/`)

- **main.jsx**
  - React DOM rendering
  - App component mounting

- **App.jsx**
  - Root React component
  - Combines LandingPage + ChatWidget

- **index.css**
  - Tailwind directives
  - Global styles
  - Custom scrollbar

#### Components (`src/components/`)

- **LandingPage.jsx** (2.1 KB)
  - Hero section
  - Feature cards
  - Call-to-action
  - Gradient background

- **ChatWidget.jsx** (4.8 KB)
  - Chat button
  - Chat window
  - Message display
  - Input handling
  - API integration

### ERP Mock Directory (`erp-mock/`)

- **requirements.txt**
  - Flask, Flask-CORS

- **app.py** (4.2 KB)
  - Flask application
  - POST /api/permit
  - GET /api/permit/status/{id}
  - GET /api/permit/list
  - JSON file storage

## File Size Summary

| Directory | Files | Total Size |
|-----------|-------|------------|
| Documentation | 8 files | ~60 KB |
| Backend Code | 12 files | ~35 KB |
| Frontend Code | 10 files | ~15 KB |
| ERP Mock | 2 files | ~5 KB |
| **Total** | **32 files** | **~115 KB** |

*Note: Excludes dependencies (node_modules, venv) and generated files*

## Key File Relationships

### Chat Flow
```
User Input
    ↓
ChatWidget.jsx
    ↓ (HTTP POST)
main.py → chat.py
    ↓
rag_engine.py
    ↓
Vector DB (faiss_index/)
    ↓
OpenAI API
    ↓
Response back to ChatWidget.jsx
```

### Permit Workflow
```
User: "I want a permit"
    ↓
chat.py (detects workflow)
    ↓
workflows.py (collects data)
    ↓
session_manager.py (stores state)
    ↓
workflows.py (submits)
    ↓
ERP Mock (app.py)
    ↓
applications.json
```

### Data Ingestion
```
crawler.py
    ↓
scraped_data.json
    ↓
vectorize.py
    ↓
faiss_index/
    ↓
Used by rag_engine.py
```

## Important Files to Configure

### Before Running

1. **backend/.env**
   - Copy from .env.example
   - Add OpenAI API key
   - Configure other settings

2. **frontend/package.json**
   - Already configured
   - Run `npm install`

3. **backend/requirements.txt**
   - Already configured
   - Run `pip install -r requirements.txt`

### Generated at Runtime

1. **backend/data/scraped_data.json**
   - Created by: `python ingestion/crawler.py`

2. **backend/data/faiss_index/**
   - Created by: `python ingestion/vectorize.py`

3. **backend/data/npa_chatbot.db**
   - Created automatically by SQLAlchemy

4. **erp-mock/data/applications.json**
   - Created automatically when first application submitted

5. **frontend/dist/**
   - Created by: `npm run build`

## Files You Should Modify

### For Customization

1. **backend/ingestion/crawler.py**
   - Add more sample data
   - Implement real web crawling

2. **frontend/src/components/ChatWidget.jsx**
   - Customize UI colors
   - Add more features

3. **frontend/tailwind.config.js**
   - Change brand colors
   - Adjust styling

4. **backend/app/rag_engine.py**
   - Modify system prompt
   - Adjust AI behavior

### For Production

1. **backend/.env**
   - Use production API keys
   - Set production URLs
   - Disable debug mode

2. **backend/app/config.py**
   - Adjust timeouts
   - Configure limits

3. **backend/app/main.py**
   - Add authentication
   - Enable rate limiting

## Files You Should NOT Modify

- **package-lock.json** - Auto-generated
- **node_modules/** - Installed dependencies
- **venv/** - Python virtual environment
- **.git/** - Git repository data
- **dist/** - Build output

## Backup Important Files

Before deployment, backup:
- ✅ All `.env` files
- ✅ `backend/data/faiss_index/`
- ✅ `backend/data/npa_chatbot.db`
- ✅ `erp-mock/data/applications.json`

## File Permissions

### Development
All files: Read/Write for owner

### Production
- **Code files:** Read-only
- **Data files:** Read/Write
- **.env files:** Read-only, restricted access
- **Log files:** Write-only for application

## Version Control

### Tracked by Git
- All source code
- Configuration templates (.env.example)
- Documentation
- Package manifests (package.json, requirements.txt)

### Ignored by Git
- .env (contains secrets)
- node_modules/
- venv/
- data/ (generated content)
- dist/ (build output)
- __pycache__/
- *.pyc

## Quick File Access

### Most Frequently Edited
1. `backend/.env` - Configuration
2. `backend/ingestion/crawler.py` - Add content
3. `frontend/src/components/ChatWidget.jsx` - UI changes
4. `backend/app/rag_engine.py` - AI behavior

### Most Frequently Read
1. `README.md` - Overview
2. `QUICK_START.md` - Setup
3. `backend/app/main.py` - API structure
4. `frontend/src/App.jsx` - UI structure

### Rarely Modified
1. `backend/app/models.py` - Data structures
2. `frontend/vite.config.js` - Build config
3. `erp-mock/app.py` - Mock API

## File Creation Order (for new setup)

1. ✅ Clone/create project directory
2. ✅ Create `backend/.env` from template
3. ✅ Install backend dependencies
4. ✅ Run `crawler.py` → creates `scraped_data.json`
5. ✅ Run `vectorize.py` → creates `faiss_index/`
6. ✅ Install frontend dependencies
7. ✅ Install ERP mock dependencies
8. ✅ Start all services
9. ✅ `npa_chatbot.db` created automatically
10. ✅ `applications.json` created on first use

---

This file structure is designed for:
- ✅ **Clear organization** - Easy to navigate
- ✅ **Separation of concerns** - Frontend/Backend/Mock separated
- ✅ **Scalability** - Easy to add new features
- ✅ **Maintainability** - Logical grouping of related files

For detailed information about any file, see the inline comments in the code.
