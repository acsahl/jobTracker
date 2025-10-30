# 🔄 Flow Diagrams

Visual representations of how WakeMeUp works.

## 📊 Daily Summary Flow

```
┌─────────────────────────────────────────────────────────────────┐
│  USER: Clicks "Summarize my day" button                         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│  QuickActions.jsx                                                │
│  • Captures button click                                         │
│  • Passes message: "Summarize my day"                           │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│  ChatInterface.jsx                                               │
│  • Adds user message to chat                                     │
│  • Shows loading indicator                                       │
│  • Calls API: sendTask("Summarize my day")                      │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│  services/api.js                                                 │
│  • POST http://localhost:8000/api/task                          │
│  • Body: { "task": "Summarize my day" }                         │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ↓ HTTP Request
┌─────────────────────────────────────────────────────────────────┐
│  Backend: server.py                                              │
│  • Receives POST /api/task                                       │
│  • Checks authentication                                         │
│  • Extracts task: "Summarize my day"                            │
│  • Calls: task_manager.handle_task()                            │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│  Task Manager Agent                                              │
│  • Receives: "Summarize my day"                                  │
│  • Detects: keyword "summarize my day"                          │
│  • Routes to: summarize_day() method                            │
└───────────────┬───────────────────────────┬─────────────────────┘
                │                           │
                ↓                           ↓
    ┌───────────────────────┐   ┌───────────────────────┐
    │  Calendar Agent       │   │  Email Agent          │
    │  • get_todays_events()│   │  • get_unread_emails()│
    └───────────┬───────────┘   └───────────┬───────────┘
                │                           │
                ↓                           ↓
    ┌─────────────────────────────────────────────┐
    │  Google Calendar API  │  Gmail API          │
    │  • Fetches events     │  • Fetches emails   │
    └───────────┬─────────────────────┬───────────┘
                │                     │
                ↓                     ↓
    ┌───────────────────────────────────────────────┐
    │  Returns:                Returns:              │
    │  [                       [                     │
    │    {                       {                   │
    │      summary: "Meeting"    subject: "Update"  │
    │      start: "10:00"        from: "boss@..."   │
    │    }                       }                   │
    │  ]                       ]                     │
    └───────────┬─────────────────────┬─────────────┘
                │                     │
                └──────────┬──────────┘
                           │
                           ↓
            ┌─────────────────────────────┐
            │  Summarizer Agent           │
            │  • summarize_day()          │
            │  • Combines calendar+emails │
            │  • Creates AI prompt        │
            └─────────────┬───────────────┘
                          │
                          ↓
            ┌─────────────────────────────┐
            │  Google Gemini API          │
            │  • Receives prompt          │
            │  • Generates summary        │
            │  • Returns friendly text    │
            └─────────────┬───────────────┘
                          │
                          ↓
            ┌──────────────────────────────────────┐
            │  Response Structure:                 │
            │  {                                    │
            │    success: true,                     │
            │    summary: "Good morning! You have   │
            │              3 meetings today...",    │
            │    calendar: { events: [...] },       │
            │    emails: { emails: [...] }          │
            │  }                                    │
            └─────────────┬────────────────────────┘
                          │
                          ↓ HTTP Response
┌─────────────────────────────────────────────────────────────────┐
│  ChatInterface.jsx                                               │
│  • Receives response                                             │
│  • Formats summary text                                          │
│  • Creates assistant message                                     │
│  • Adds to chat display                                          │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│  Message.jsx                                                     │
│  • Displays formatted summary                                    │
│  • Shows timestamp                                               │
│  • Applies styling                                               │
└───────────────────────────┬─────────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────────┐
│  USER: Sees summary in chat interface                           │
└─────────────────────────────────────────────────────────────────┘
```

## 🔐 Authentication Flow

```
┌──────────────────────────────────────────────────────────────┐
│  USER: Opens http://localhost:3000                           │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  App.jsx                                                      │
│  • Checks: isAuthenticated = false                           │
│  • Renders: AuthButton component                             │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  USER: Clicks "Sign in with Google" button                   │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  AuthButton.jsx                                               │
│  • onClick handler triggered                                  │
│  • Calls: initiateLogin()                                     │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  services/api.js                                              │
│  • GET http://localhost:8000/auth/login                      │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  Backend: server.py                                           │
│  • Receives GET /auth/login                                   │
│  • Creates OAuth Flow                                         │
│  • Generates authorization_url                                │
│  • Returns: { "auth_url": "https://accounts.google.com..." } │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  AuthButton.jsx                                               │
│  • Receives auth_url                                          │
│  • Redirects: window.location.href = auth_url                │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  Google OAuth Page                                            │
│  • User sees Google sign-in                                   │
│  • Selects Google account                                     │
│  • Reviews permissions:                                       │
│    - Read calendar events                                     │
│    - Read Gmail messages                                      │
│  • Clicks "Allow"                                             │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  Google redirects to:                                         │
│  http://localhost:8000/auth/callback?code=ABC123...          │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  Backend: server.py                                           │
│  • Receives GET /auth/callback                                │
│  • Extracts authorization code                                │
│  • Exchanges code for credentials                             │
│  • Stores credentials in memory                               │
│  • Sets credentials on all agents                             │
│  • Redirects to: http://localhost:3000?auth=success          │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  App.jsx                                                      │
│  • Detects: ?auth=success in URL                             │
│  • Sets: isAuthenticated = true                              │
│  • Cleans URL (removes query params)                         │
│  • Renders: ChatInterface component                          │
└────────────────────────┬─────────────────────────────────────┘
                         │
                         ↓
┌──────────────────────────────────────────────────────────────┐
│  USER: Sees chat interface, ready to use!                    │
└──────────────────────────────────────────────────────────────┘
```

## 📧 Email Retrieval Flow

```
User Query: "Check my emails"
        ↓
Task Manager Agent
  • Detects keyword: "email"
  • Routes to: email_agent.get_unread_emails()
        ↓
Email Agent
  • Builds Gmail API request
  • Query: 'is:unread'
  • Max results: 10
        ↓
Gmail API
  • Returns message IDs: [id1, id2, id3...]
        ↓
Email Agent (for each message)
  • Fetches full message details
  • Extracts headers (Subject, From, Date)
  • Parses email body:
    - Checks for 'data' in body
    - Handles multipart MIME
    - Decodes base64
    - Returns plain text
        ↓
Email Agent
  • Formats all emails:
    [
      { subject, from, date, snippet, body },
      { subject, from, date, snippet, body },
      ...
    ]
  • Returns structured response
        ↓
Frontend
  • Displays email list
  • Shows subject, sender, preview
```

## 📅 Calendar Retrieval Flow

```
User Query: "What's on my calendar today?"
        ↓
Task Manager Agent
  • Detects keyword: "calendar"
  • Routes to: calendar_agent.get_todays_events()
        ↓
Calendar Agent
  • Calculates today's date range:
    - start_of_day: 00:00:00 UTC
    - end_of_day: 23:59:59 UTC
  • Builds Calendar API request
        ↓
Google Calendar API
  • Fetches events for date range
  • Returns events sorted by start time
        ↓
Calendar Agent
  • Formats each event:
    - Extracts summary (title)
    - Parses start/end times
    - Gets location
    - Gets description
  • Returns:
    {
      success: true,
      events: [...],
      count: 5
    }
        ↓
Frontend
  • Displays calendar events
  • Shows time, title, location
```

## 🤖 AI Summarization Flow

```
Input: Calendar events + Emails
        ↓
Summarizer Agent
  • _format_calendar_events()
    → "- Meeting at 10:00 (Room A)"
  • _format_emails()
    → "1. From: boss@...\n   Subject: ..."
        ↓
Build AI Prompt
┌────────────────────────────────────────┐
│ You are a helpful personal assistant.  │
│ Summarize the user's day.              │
│                                         │
│ **Calendar Events:**                   │
│ - Meeting at 10:00                     │
│ - Lunch at 12:30                       │
│                                         │
│ **Unread Emails:**                     │
│ 1. From: boss@example.com              │
│    Subject: Q4 Planning                │
│    Preview: Let's discuss...           │
│                                         │
│ Provide:                                │
│ 1. Brief schedule overview             │
│ 2. Key email highlights                │
│ 3. Urgent items                        │
│ 4. Friendly tone                       │
└────────────────────────────────────────┘
        ↓
Google Gemini API
  • Processes prompt
  • Analyzes content
  • Generates natural response
        ↓
AI Response
┌────────────────────────────────────────┐
│ Good morning! You have a busy day      │
│ ahead:                                  │
│                                         │
│ 📅 Your Schedule:                      │
│ • 10:00 AM - Team meeting (Room A)     │
│ • 12:30 PM - Lunch with Sarah          │
│                                         │
│ 📧 Email Highlights:                   │
│ • Your boss wants to discuss Q4        │
│   planning - seems important!          │
│ • 2 other messages waiting             │
│                                         │
│ ✨ Priority: The Q4 planning email     │
│    looks urgent, you might want to     │
│    review it before the team meeting.  │
└────────────────────────────────────────┘
        ↓
Return to Frontend
  • Display formatted summary
```

## 🔄 Error Handling Flow

```
User Request
     ↓
Frontend → Backend
     ↓
┌────────────────────┐
│ Check Auth         │
│ ├─ Not Auth? ──→ Return 401 Error
│ └─ Auth? → Continue
└────────────────────┘
     ↓
┌────────────────────┐
│ Process Task       │
│ ├─ Unknown task? ──→ Return error message
│ └─ Valid task? → Continue
└────────────────────┘
     ↓
┌────────────────────┐
│ Call Agent         │
│ ├─ API Error? ──→ Catch & return error
│ ├─ Timeout? ──→ Catch & return error
│ └─ Success? → Continue
└────────────────────┘
     ↓
Return Response
     ↓
Frontend
  • Displays result or error message
  • Shows user-friendly error text
```

## 🎨 Component Hierarchy

```
App.jsx
 │
 ├─ Header.jsx
 │   └─ Logo + Tagline
 │
 └─ (Conditional Rendering)
     │
     ├─ IF NOT AUTHENTICATED:
     │   └─ AuthButton.jsx
     │       └─ Google Sign-In Button
     │
     └─ IF AUTHENTICATED:
         └─ ChatInterface.jsx
             │
             ├─ messages.map()
             │   └─ Message.jsx (for each message)
             │       ├─ Avatar
             │       ├─ Message Text
             │       └─ Timestamp
             │
             ├─ QuickActions.jsx
             │   └─ Action Buttons
             │       ├─ "Summarize my day"
             │       ├─ "Today's events"
             │       ├─ "Check emails"
             │       └─ "This week"
             │
             └─ Input Container
                 ├─ Textarea (user input)
                 └─ Send Button
```

## 📊 Data Structure Flow

```
User Input (String)
"Summarize my day"
        ↓
Frontend (JSON)
{
  "task": "Summarize my day",
  "params": null
}
        ↓
Backend Processing
        ↓
External APIs (Raw Data)
Calendar: [{ id, summary, start, end, location, ... }]
Gmail: [{ id, threadId, payload: { headers: [...], body: {...} } }]
        ↓
Agent Processing (Structured Data)
{
  calendar: {
    events: [{ summary, start, end, location }],
    count: 3
  },
  emails: {
    emails: [{ subject, from, date, snippet }],
    count: 5
  }
}
        ↓
AI Processing (Natural Language)
"Good morning! You have 3 meetings today..."
        ↓
Response (JSON)
{
  "success": true,
  "summary": "Good morning! You have...",
  "calendar": { events: [...], count: 3 },
  "emails": { emails: [...], count: 5 }
}
        ↓
Frontend Display (JSX/HTML)
<div className="message">
  Good morning! You have...
</div>
```

---

These diagrams show the complete flow of data through the WakeMeUp system!

