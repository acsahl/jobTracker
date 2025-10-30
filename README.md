# 💼 WakeMeUp - Job Application Tracker

An AI-powered job application tracker that automatically scans your emails to track where you've applied, who's rejected you, and which companies want to interview you. Built with Google's Generative AI (Gemini) and a beautiful Sankey-style dashboard.

## 🌟 Features

- **📊 Smart Email Scanning**: Automatically finds job application emails from the last 30-90 days
- **🏢 Company Detection**: Intelligently extracts company names from emails
- **📈 Status Tracking**: Categorizes applications as Applied → Interview → Offer or Rejected
- **🎨 Sankey Diagram UI**: Beautiful flow visualization showing your application pipeline
- **📞 Interview Detection**: Highlights companies that want to interview you
- **❌ Rejection Tracking**: Shows which companies rejected you
- **🤖 Multi-Agent Architecture**: Specialized agents for email parsing, company extraction, and categorization
- **🔒 Secure OAuth**: Google OAuth 2.0 authentication for secure Gmail access

## 🏗️ Architecture

The system follows a multi-agent architecture:

```
[User Interface (React)]
        ↓
[Task Manager Agent] — receives user requests
        ↓
    ┌───┴───┬───────────┬──────────┐
    ↓       ↓           ↓          ↓
[Calendar] [Email] [Summarizer] [Output]
   Agent    Agent     Agent       Agent
```

### Agent Responsibilities

1. **Task Manager Agent**: Orchestrates all other agents and routes user requests
2. **Calendar Agent**: Fetches events from Google Calendar API
3. **Email Agent**: Pulls emails from Gmail API
4. **Summarizer Agent**: Uses Gemini model to condense information
5. **Output Agent**: Generates friendly summaries for users

## 📁 Project Structure

```
wakemeup/
├── backend/                 # Python backend with FastAPI
│   ├── agents/             # Agent implementations
│   │   ├── calendar_agent.py
│   │   ├── email_agent.py
│   │   ├── summarizer_agent.py
│   │   └── task_manager_agent.py
│   ├── server.py           # FastAPI server
│   └── requirements.txt    # Python dependencies
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── services/      # API services
│   │   └── App.jsx        # Main app component
│   └── package.json       # Node dependencies
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- Node.js 16+
- Google Cloud Project with:
  - Gemini API enabled
  - Google Calendar API enabled
  - Gmail API enabled
  - OAuth 2.0 credentials configured

### Step 1: Google Cloud Setup

1. **Create a Google Cloud Project**
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select an existing one

2. **Enable APIs**
   - Enable Google Calendar API
   - Enable Gmail API
   - Enable Generative Language API (for Gemini)

3. **Create OAuth 2.0 Credentials**
   - Go to "Credentials" → "Create Credentials" → "OAuth client ID"
   - Application type: Web application
   - Authorized redirect URIs: `http://localhost:8000/auth/callback`
   - Download the client configuration

4. **Get Gemini API Key**
   - Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create an API key for Gemini

### Step 2: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env and add your credentials:
# GOOGLE_API_KEY=your_gemini_api_key
# GOOGLE_CLIENT_ID=your_oauth_client_id
# GOOGLE_CLIENT_SECRET=your_oauth_client_secret
```

### Step 3: Frontend Setup

```bash
# Open a new terminal and navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

### Step 4: Start the Backend Server

```bash
# In the backend directory (with venv activated)
cd backend
python server.py
```

The backend will run on `http://localhost:8000`

### Step 5: Access the Application

1. Open your browser and go to `http://localhost:3000`
2. Click "Sign in with Google"
3. Authorize the application to access your Calendar and Gmail
4. Start using your personal assistant!

## 💬 Usage Examples

Once authenticated, you can ask your assistant to:

### Quick Actions (Click buttons)
- 📊 Summarize my day
- 📅 Today's events
- 📧 Check emails
- 📆 This week

### Natural Language Requests
- "Summarize my day"
- "What's on my calendar today?"
- "Show me my unread emails"
- "What events do I have this week?"
- "Check my schedule for today"

## 🔧 Configuration

### Backend Configuration

Edit `backend/.env`:

```env
# Gemini API Key
GOOGLE_API_KEY=your_api_key_here

# OAuth 2.0 Credentials
GOOGLE_CLIENT_ID=your_client_id.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=your_client_secret

# Server Settings
PORT=8000
HOST=localhost
```

### Frontend Configuration

The frontend is configured to connect to `http://localhost:8000` by default. 

If you need to change the backend URL, edit `frontend/src/services/api.js`:

```javascript
const API_BASE_URL = 'http://localhost:8000'
```

## 🛠️ API Endpoints

### Authentication
- `GET /auth/login` - Initiate OAuth flow
- `GET /auth/callback` - OAuth callback handler
- `GET /api/status` - Check authentication status

### Tasks
- `POST /api/task` - Handle task requests
  ```json
  {
    "task": "Summarize my day",
    "params": {}
  }
  ```

### Calendar
- `GET /api/calendar/today` - Get today's events

### Email
- `GET /api/emails/unread` - Get unread emails
- `POST /api/draft-reply` - Draft an email reply

## 🎨 Customization

### Adding New Agents

1. Create a new agent file in `backend/agents/`
2. Implement the agent class with necessary methods
3. Register the agent in `task_manager_agent.py`
4. Add routing logic in the `handle_task` method

### Customizing the UI

- Modify components in `frontend/src/components/`
- Update styles in the corresponding `.css` files
- The color scheme uses:
  - Primary: `#667eea` to `#764ba2` (purple gradient)
  - Secondary: `#f093fb` to `#f5576c` (pink gradient)

## 🔒 Security Notes

- OAuth tokens are stored in memory (not production-ready)
- For production, implement proper token storage (database, encrypted storage)
- Use HTTPS in production
- Set appropriate CORS origins
- Never commit `.env` files to version control

## 🐛 Troubleshooting

### Authentication Issues

**Problem**: "Not authenticated" error
- **Solution**: Click "Sign in with Google" and complete the OAuth flow
- Make sure your OAuth credentials are correctly configured in `.env`

**Problem**: OAuth redirect fails
- **Solution**: Verify the redirect URI in Google Cloud Console matches `http://localhost:8000/auth/callback`

### API Errors

**Problem**: Calendar/Gmail API errors
- **Solution**: Ensure the APIs are enabled in Google Cloud Console
- Check that you've granted the necessary permissions during OAuth

**Problem**: Gemini API errors
- **Solution**: Verify your API key is valid and the Generative Language API is enabled

### Connection Issues

**Problem**: Frontend can't connect to backend
- **Solution**: Ensure the backend server is running on port 8000
- Check CORS configuration in `backend/server.py`

## 📚 Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Google Generative AI**: Gemini model for summarization
- **Google API Client**: Calendar and Gmail integration
- **Python 3.9+**: Core language

### Frontend
- **React 18**: UI library
- **Vite**: Build tool and dev server
- **Axios**: HTTP client
- **Lucide React**: Icons
- **date-fns**: Date formatting

## 🚧 Future Enhancements

- [ ] Add task creation and management
- [ ] Implement email sending functionality
- [ ] Add calendar event creation
- [ ] Support for multiple Google accounts
- [ ] Dark mode toggle
- [ ] Voice input support
- [ ] Mobile app version
- [ ] Persistent chat history
- [ ] Scheduled daily summaries
- [ ] Integration with other services (Slack, Notion, etc.)

## 📄 License

MIT License - feel free to use this project for your own purposes!

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 💡 Credits

Built with Google's Generative AI (Gemini) and following the multi-agent architecture pattern.

---

**Note**: This is a demo application. For production use, implement proper security measures, error handling, and token storage.

## 🆘 Support

If you encounter any issues or have questions:
1. Check the Troubleshooting section
2. Review the Google Cloud Console setup
3. Ensure all APIs are enabled and credentials are correct
4. Check the browser console and terminal logs for errors

Happy automating! 🚀

