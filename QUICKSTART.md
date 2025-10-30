# ⚡ Quick Start Guide

Get WakeMeUp running in 10 minutes!

## 🎯 Goal

By the end of this guide, you'll have a working personal assistant that can:
- ✅ Summarize your day
- ✅ Show calendar events
- ✅ Read and summarize emails

## 📝 Step-by-Step

### 1️⃣ Get Google Credentials (5 minutes)

#### A. Get Gemini API Key
1. Go to https://makersuite.google.com/app/apikey
2. Click "Create API Key"
3. Copy the key (starts with `AIzaSy...`)

#### B. Get OAuth Credentials
1. Go to https://console.cloud.google.com/
2. Create a new project
3. Enable these APIs:
   - Google Calendar API
   - Gmail API
4. Go to "Credentials" → "Create Credentials" → "OAuth client ID"
5. Type: Web application
6. Redirect URI: `http://localhost:8000/auth/callback`
7. Copy **Client ID** and **Client Secret**

### 2️⃣ Setup the Project (3 minutes)

```bash
# Run the setup script
chmod +x setup.sh
./setup.sh

# Configure credentials
nano backend/.env
# or
code backend/.env
```

Paste your credentials:
```env
GOOGLE_API_KEY=AIzaSy...
GOOGLE_CLIENT_ID=123456789.apps.googleusercontent.com
GOOGLE_CLIENT_SECRET=GOCSPX-...
```

Save and exit (Ctrl+X, then Y, then Enter in nano).

### 3️⃣ Start the Application (2 minutes)

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate
python server.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### 4️⃣ Use It! (1 minute)

1. Open http://localhost:3000
2. Click "Sign in with Google"
3. Allow permissions
4. Click "📊 Summarize my day"

## 🎉 Success!

You should now see:
- Your calendar events for today
- Summary of unread emails
- AI-generated overview

## 🚀 What to Try

**Quick Actions:**
- 📊 Summarize my day
- 📅 Today's events
- 📧 Check emails
- 📆 This week

**Natural Language:**
- "What's on my schedule?"
- "Do I have any meetings today?"
- "Show me my emails"

## ❓ Something Wrong?

### Backend won't start
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
python server.py
```

### Frontend won't start
```bash
cd frontend
npm install
npm run dev
```

### "Not authenticated" error
1. Make sure backend is running
2. Click "Sign in with Google"
3. Complete the OAuth flow

### Can't see events/emails
1. Check you're using the right Google account
2. Make sure you granted permissions
3. Check backend terminal for errors

## 📚 Learn More

- Full guide: [SETUP_GUIDE.md](SETUP_GUIDE.md)
- Architecture: [ARCHITECTURE.md](ARCHITECTURE.md)
- README: [README.md](README.md)

---

**Total time: ~10 minutes** ⏱️

