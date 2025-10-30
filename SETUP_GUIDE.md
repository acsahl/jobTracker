# 🚀 WakeMeUp Setup Guide

Complete step-by-step guide to get your personal assistant up and running.

## 📋 Prerequisites Checklist

- [ ] Python 3.9 or higher installed
- [ ] Node.js 16 or higher installed
- [ ] A Google account
- [ ] Text editor (VS Code, Sublime, etc.)

## 🔧 Part 1: Google Cloud Configuration

### 1.1 Create a Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click "Select a project" → "New Project"
3. Name your project (e.g., "WakeMeUp Assistant")
4. Click "Create"

### 1.2 Enable Required APIs

1. In the Google Cloud Console, go to "APIs & Services" → "Library"

2. **Enable Google Calendar API**:
   - Search for "Google Calendar API"
   - Click on it and click "Enable"

3. **Enable Gmail API**:
   - Search for "Gmail API"
   - Click on it and click "Enable"

4. **Enable Generative Language API** (for Gemini):
   - Search for "Generative Language API"
   - Click on it and click "Enable"

### 1.3 Create OAuth 2.0 Credentials

1. Go to "APIs & Services" → "Credentials"
2. Click "Create Credentials" → "OAuth client ID"
3. If prompted, configure the OAuth consent screen:
   - User Type: External
   - App name: WakeMeUp
   - User support email: your email
   - Developer contact: your email
   - Add scopes: 
     - `https://www.googleapis.com/auth/calendar.readonly`
     - `https://www.googleapis.com/auth/gmail.readonly`
   - Add test users: your email address

4. Create OAuth Client ID:
   - Application type: **Web application**
   - Name: WakeMeUp Web Client
   - Authorized redirect URIs: `http://localhost:8000/auth/callback`
   - Click "Create"

5. **Save your credentials**:
   - Copy the **Client ID** (ends with `.apps.googleusercontent.com`)
   - Copy the **Client Secret**

### 1.4 Get Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key"
3. Select your Google Cloud project
4. Copy the generated API key

## 💻 Part 2: Local Setup

### 2.1 Quick Setup (Recommended)

If you're on macOS/Linux, use the setup script:

```bash
chmod +x setup.sh
./setup.sh
```

Then skip to step 2.3.

### 2.2 Manual Setup

#### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# macOS/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### Frontend Setup

```bash
# Open a new terminal
cd frontend

# Install dependencies
npm install
```

### 2.3 Configure Environment Variables

1. In the `backend` directory, create a `.env` file:

```bash
cd backend
cp .env.example .env
```

2. Edit `backend/.env` and add your credentials:

```env
# Replace with your actual values
GOOGLE_API_KEY=AIzaSy...your_gemini_api_key
GOOGLE_CLIENT_ID=123456789-abc.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=GOCSPX-your_client_secret

# These can stay as-is
PORT=8000
HOST=localhost
```

3. Save the file.

## ▶️ Part 3: Running the Application

### 3.1 Start the Backend

```bash
# In the backend directory with venv activated
cd backend
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

python server.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 3.2 Start the Frontend

Open a **new terminal** window:

```bash
cd frontend
npm run dev
```

You should see:
```
  VITE v5.0.7  ready in 500 ms

  ➜  Local:   http://localhost:3000/
```

### 3.3 Open the Application

1. Open your browser and go to `http://localhost:3000`
2. You should see the WakeMeUp welcome screen
3. Click **"Sign in with Google"**
4. Follow the Google OAuth flow:
   - Select your Google account
   - Click "Allow" to grant permissions
5. You'll be redirected back to the app

## ✅ Verification

After signing in, you should be able to:

1. **Test the interface**: You should see a chat interface
2. **Click "Summarize my day"**: Should fetch your calendar and emails
3. **Try other quick actions**: Calendar, emails, etc.

## 🐛 Common Issues

### Issue: "Not authenticated" error

**Solution**: 
1. Make sure you clicked "Sign in with Google"
2. Complete the entire OAuth flow
3. Check that your credentials in `.env` are correct

### Issue: "OAuth redirect failed"

**Solution**:
1. Verify the redirect URI in Google Cloud Console
2. It must be exactly: `http://localhost:8000/auth/callback`
3. Make sure backend is running on port 8000

### Issue: "Calendar API error" or "Gmail API error"

**Solution**:
1. Ensure APIs are enabled in Google Cloud Console
2. Check you're using the correct Google account
3. Verify you granted all permissions during OAuth

### Issue: "Failed to generate summary"

**Solution**:
1. Check your Gemini API key is correct
2. Ensure Generative Language API is enabled
3. Check backend logs for detailed error

### Issue: Backend won't start

**Solution**:
```bash
# Make sure you're in the backend directory
cd backend

# Activate venv
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt

# Try starting again
python server.py
```

### Issue: Frontend won't start

**Solution**:
```bash
# Make sure you're in the frontend directory
cd frontend

# Clear node modules and reinstall
rm -rf node_modules
npm install

# Try starting again
npm run dev
```

## 🔍 Checking Logs

### Backend Logs
The terminal running `python server.py` will show:
- API requests
- Authentication events
- Any errors

### Frontend Logs
1. Open browser Developer Tools (F12)
2. Go to Console tab
3. Look for any error messages

### Network Logs
1. Open Developer Tools → Network tab
2. Try an action (e.g., "Summarize my day")
3. Check if requests to `localhost:8000` are successful

## 📱 Testing the Application

Try these tasks to verify everything works:

1. **Daily Summary**:
   - Click "Summarize my day"
   - Should show calendar events and email summary

2. **Calendar**:
   - Click "Today's events"
   - Should list your Google Calendar events

3. **Emails**:
   - Click "Check emails"
   - Should show unread Gmail messages

4. **Natural Language**:
   - Type: "What's on my schedule today?"
   - Should understand and show calendar

## 🎉 Success!

If everything is working, you now have:
- ✅ A running personal assistant
- ✅ Connected to your Google Calendar
- ✅ Connected to your Gmail
- ✅ AI-powered summarization with Gemini

## 🔜 Next Steps

1. **Customize the UI**: Edit files in `frontend/src/components/`
2. **Add new agents**: Create new agents in `backend/agents/`
3. **Extend functionality**: Add more task types in `task_manager_agent.py`

## 📚 Additional Resources

- [Google Cloud Console](https://console.cloud.google.com/)
- [Google AI Studio](https://makersuite.google.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)

## 🆘 Still Need Help?

1. Check the main [README.md](README.md)
2. Review error messages carefully
3. Ensure all credentials are correctly configured
4. Verify all APIs are enabled in Google Cloud Console

---

**Happy automating!** 🚀

