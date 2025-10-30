# 📂 Project Structure

Complete overview of all files and their purposes.

```
wakemeup/
│
├── 📄 README.md                    # Main documentation
├── 📄 QUICKSTART.md                # 10-minute setup guide
├── 📄 SETUP_GUIDE.md               # Detailed setup instructions
├── 📄 ARCHITECTURE.md              # Technical architecture docs
├── 📄 PROJECT_STRUCTURE.md         # This file
├── 📄 .gitignore                   # Git ignore rules
├── 📄 .env.example                 # Environment variables template
└── 🔧 setup.sh                     # Automated setup script
│
├── 🐍 backend/                     # Python backend
│   ├── 📄 __init__.py              # Package initialization
│   ├── 📄 requirements.txt         # Python dependencies
│   ├── 📄 .env.example             # Backend env template
│   ├── 🚀 server.py                # FastAPI server (main entry)
│   │
│   └── 🤖 agents/                  # Multi-agent system
│       ├── 📄 __init__.py
│       ├── 🧠 task_manager_agent.py    # Main orchestrator
│       ├── 📅 calendar_agent.py        # Google Calendar integration
│       ├── 📧 email_agent.py           # Gmail integration
│       └── ✨ summarizer_agent.py      # Gemini AI summarization
│
└── ⚛️  frontend/                   # React frontend
    ├── 📄 package.json             # Node dependencies
    ├── 📄 vite.config.js           # Vite configuration
    ├── 📄 index.html               # HTML entry point
    │
    └── src/                        # Source code
        ├── 📄 main.jsx             # React entry point
        ├── 📄 App.jsx              # Main app component
        ├── 📄 App.css              # App styles
        ├── 📄 index.css            # Global styles
        │
        ├── 🎨 components/          # React components
        │   ├── Header.jsx          # Top header
        │   ├── Header.css
        │   ├── AuthButton.jsx      # Google sign-in button
        │   ├── AuthButton.css
        │   ├── ChatInterface.jsx   # Main chat UI
        │   ├── ChatInterface.css
        │   ├── Message.jsx         # Individual message
        │   ├── Message.css
        │   ├── QuickActions.jsx    # Quick action buttons
        │   └── QuickActions.css
        │
        └── 🌐 services/            # API services
            └── api.js              # Backend API client
```

## 📊 File Categories

### Documentation (6 files)
- `README.md` - Start here! Main project documentation
- `QUICKSTART.md` - Get running in 10 minutes
- `SETUP_GUIDE.md` - Step-by-step detailed setup
- `ARCHITECTURE.md` - Technical deep dive
- `PROJECT_STRUCTURE.md` - This file structure overview

### Configuration (5 files)
- `.env.example` - Environment variable template (root)
- `backend/.env.example` - Backend env template
- `.gitignore` - Git ignore patterns
- `setup.sh` - Automated setup script
- `vite.config.js` - Frontend build config

### Backend (6 Python files)
- `server.py` - FastAPI server, OAuth, API endpoints
- `task_manager_agent.py` - Routes requests to agents
- `calendar_agent.py` - Google Calendar operations
- `email_agent.py` - Gmail operations
- `summarizer_agent.py` - AI summarization with Gemini

### Frontend (13 JavaScript/CSS files)
- `main.jsx` - React initialization
- `App.jsx` - Main component, auth logic
- `Header.jsx` - Top navigation bar
- `AuthButton.jsx` - Google OAuth login
- `ChatInterface.jsx` - Chat UI and logic
- `Message.jsx` - Message display
- `QuickActions.jsx` - Quick action buttons
- `api.js` - HTTP client for backend

## 🔑 Key Files to Know

### Must Configure
1. `backend/.env` - **Your API credentials** (created from .env.example)

### Main Entry Points
1. `backend/server.py` - Start backend server
2. `frontend/src/main.jsx` - Start frontend

### Core Logic
1. `backend/agents/task_manager_agent.py` - Request routing
2. `frontend/src/components/ChatInterface.jsx` - UI logic

### Customization Targets
1. `frontend/src/components/*.css` - Change appearance
2. `backend/agents/*_agent.py` - Add new capabilities
3. `frontend/src/components/QuickActions.jsx` - Add quick actions

## 📝 File Sizes (Approximate)

```
README.md                    ~8 KB
SETUP_GUIDE.md              ~6 KB
ARCHITECTURE.md             ~12 KB
server.py                    ~6 KB
task_manager_agent.py        ~3 KB
calendar_agent.py            ~4 KB
email_agent.py               ~5 KB
summarizer_agent.py          ~4 KB
ChatInterface.jsx            ~5 KB
App.jsx                      ~3 KB
```

## 🚀 Development Workflow

### Adding a New Feature

1. **Backend Agent** (`backend/agents/new_agent.py`)
   - Create agent class
   - Implement methods
   - Add to task_manager_agent.py

2. **API Endpoint** (`backend/server.py`)
   - Add new route
   - Connect to agent
   - Return data

3. **Frontend Component** (`frontend/src/components/NewComponent.jsx`)
   - Create component
   - Add to ChatInterface.jsx
   - Style with CSS

4. **API Service** (`frontend/src/services/api.js`)
   - Add API call function
   - Use in component

### Modifying Existing Features

**Change UI:**
- Edit `frontend/src/components/*.jsx` (structure)
- Edit `frontend/src/components/*.css` (styling)

**Change Agent Logic:**
- Edit `backend/agents/*_agent.py`

**Change Routing:**
- Edit `backend/agents/task_manager_agent.py`

**Change API:**
- Edit `backend/server.py`

## 🎯 Quick Reference

| Task | File to Edit |
|------|--------------|
| Change colors | `frontend/src/App.css`, `frontend/src/index.css` |
| Add quick action | `frontend/src/components/QuickActions.jsx` |
| Modify calendar logic | `backend/agents/calendar_agent.py` |
| Add new task type | `backend/agents/task_manager_agent.py` |
| Change AI prompts | `backend/agents/summarizer_agent.py` |
| Add new API endpoint | `backend/server.py` |
| Modify message display | `frontend/src/components/Message.jsx` |

## 📦 Dependencies

### Python (backend/requirements.txt)
- `google-genai` - Gemini AI SDK
- `google-generativeai` - Alternative Gemini SDK
- `google-auth-oauthlib` - OAuth authentication
- `google-api-python-client` - Calendar/Gmail APIs
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `python-dotenv` - Environment variables

### JavaScript (frontend/package.json)
- `react` - UI library
- `react-dom` - React DOM renderer
- `vite` - Build tool
- `axios` - HTTP client
- `lucide-react` - Icons
- `date-fns` - Date formatting

## 🔄 Data Flow Through Files

```
User clicks button
   ↓
QuickActions.jsx
   ↓
ChatInterface.jsx
   ↓
services/api.js
   ↓
[HTTP Request]
   ↓
backend/server.py
   ↓
agents/task_manager_agent.py
   ↓
agents/calendar_agent.py OR agents/email_agent.py
   ↓
[Google API]
   ↓
agents/summarizer_agent.py (Gemini AI)
   ↓
[Response back through same path]
   ↓
Message.jsx (displays result)
```

## 📈 Lines of Code

Approximate line counts:

```
Backend Python:     ~600 lines
Frontend JSX:       ~500 lines
Frontend CSS:       ~400 lines
Documentation:      ~1500 lines
Total:             ~3000 lines
```

## 🎨 Asset Files

### Current
- No images (uses emojis: 🌅 📅 📧 🤖)
- No fonts (uses system fonts)
- No icons (uses SVG and emojis)

### To Add Custom Assets
1. Create `frontend/public/` folder
2. Add images/icons
3. Reference in components

---

**Pro Tip:** Start with `QUICKSTART.md` to get running, then explore files as needed!

