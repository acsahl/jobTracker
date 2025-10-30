# 🏗️ WakeMeUp Architecture Documentation

## Overview

WakeMeUp is a multi-agent personal assistant system that uses specialized agents to handle different aspects of task automation. This document explains the architecture, data flow, and design decisions.

## System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface                        │
│                  (React Frontend)                        │
│  ┌────────────┐  ┌───────────┐  ┌──────────────┐       │
│  │ Chat UI    │  │ Auth UI   │  │ Quick Actions│       │
│  └────────────┘  └───────────┘  └──────────────┘       │
└─────────────────────────────────────────────────────────┘
                         │
                         ↓ HTTP/REST API
┌─────────────────────────────────────────────────────────┐
│                   Backend API Server                     │
│                     (FastAPI)                            │
│  ┌────────────────────────────────────────────────┐     │
│  │          OAuth 2.0 Authentication              │     │
│  └────────────────────────────────────────────────┘     │
│                         │                                │
│                         ↓                                │
│  ┌────────────────────────────────────────────────┐     │
│  │         Task Manager Agent (Orchestrator)      │     │
│  └────────────────────────────────────────────────┘     │
│           │              │              │                │
│           ↓              ↓              ↓                │
│  ┌──────────────┐ ┌────────────┐ ┌──────────────┐      │
│  │  Calendar    │ │   Email    │ │  Summarizer  │      │
│  │   Agent      │ │   Agent    │ │    Agent     │      │
│  └──────────────┘ └────────────┘ └──────────────┘      │
└─────────────────────────────────────────────────────────┘
         │                 │                │
         ↓                 ↓                ↓
┌─────────────────────────────────────────────────────────┐
│              External Services & APIs                    │
│  ┌──────────┐  ┌──────────┐  ┌───────────────────┐     │
│  │ Google   │  │  Gmail   │  │  Google Gemini    │     │
│  │ Calendar │  │   API    │  │  (AI Model)       │     │
│  │   API    │  │          │  │                   │     │
│  └──────────┘  └──────────┘  └───────────────────┘     │
└─────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Frontend (React)

**Technology Stack:**
- React 18
- Vite (build tool)
- Axios (HTTP client)
- CSS3 (styling)

**Key Components:**

#### App.jsx
- Main application component
- Handles authentication state
- Routes between auth and chat interfaces

#### ChatInterface.jsx
- Main chat UI
- Message handling and display
- Task submission to backend
- Response formatting

#### AuthButton.jsx
- Google OAuth login button
- Initiates OAuth flow
- Handles login state

#### Message.jsx
- Individual message display
- Markdown-like formatting
- Timestamp display

#### QuickActions.jsx
- Pre-defined action buttons
- Common tasks (daily summary, calendar, emails)

**Data Flow:**
1. User interacts with UI (clicks button or types message)
2. Request sent to backend via Axios
3. Response received and formatted
4. UI updates with new message

### 2. Backend API (FastAPI)

**Technology Stack:**
- FastAPI (modern Python web framework)
- Uvicorn (ASGI server)
- Python 3.9+

**Key Endpoints:**

#### Authentication
- `GET /auth/login`: Initiates OAuth 2.0 flow
- `GET /auth/callback`: Handles OAuth callback
- `GET /api/status`: Checks authentication status

#### Task Processing
- `POST /api/task`: Main task handling endpoint
  - Receives natural language requests
  - Routes to appropriate agent
  - Returns structured response

#### Specific APIs
- `GET /api/calendar/today`: Direct calendar access
- `GET /api/emails/unread`: Direct email access
- `POST /api/draft-reply`: Email reply drafting

**Security:**
- CORS middleware for cross-origin requests
- OAuth 2.0 for secure Google API access
- Token-based authentication

### 3. Multi-Agent System

#### Task Manager Agent

**Role:** Orchestrator
**Responsibilities:**
- Receives all user requests
- Parses intent from natural language
- Routes to appropriate specialized agents
- Coordinates multi-agent workflows
- Aggregates results

**Request Routing Logic:**
```python
if "summarize my day" in task:
    → fetch calendar + emails + summarize
elif "calendar" in task:
    → calendar agent
elif "email" in task:
    → email agent
elif "draft" in task:
    → summarizer agent (draft mode)
```

#### Calendar Agent

**Role:** Calendar data provider
**Responsibilities:**
- Authenticate with Google Calendar API
- Fetch today's events
- Fetch upcoming events (configurable days)
- Format event data

**Data Structure:**
```python
{
    "success": True,
    "events": [
        {
            "summary": "Meeting Title",
            "start": "2025-10-29T10:00:00Z",
            "end": "2025-10-29T11:00:00Z",
            "location": "Conference Room A",
            "description": "..."
        }
    ],
    "count": 5
}
```

#### Email Agent

**Role:** Email data provider
**Responsibilities:**
- Authenticate with Gmail API
- Fetch unread emails
- Fetch recent emails
- Extract email body from complex MIME structures
- Format email data

**Data Structure:**
```python
{
    "success": True,
    "emails": [
        {
            "id": "abc123",
            "subject": "Important Update",
            "from": "sender@example.com",
            "date": "Mon, 28 Oct 2025",
            "snippet": "Preview text...",
            "body": "Full email content..."
        }
    ],
    "count": 10
}
```

#### Summarizer Agent

**Role:** AI-powered content processor
**Responsibilities:**
- Use Gemini AI model for text generation
- Summarize calendar events and emails
- Draft email replies
- Generate conversational summaries

**Capabilities:**
1. **Daily Summary**: Combines calendar + emails into friendly overview
2. **Email Summary**: Condenses multiple emails
3. **Reply Drafting**: Generates contextual email responses

**Prompt Engineering:**
```python
prompt = f"""
You are a helpful personal assistant. Summarize the user's day.

**Calendar Events:**
{calendar_events}

**Unread Emails:**
{emails}

Provide:
1. Brief overview of schedule
2. Key email highlights
3. Urgent items
4. Friendly, conversational tone
"""
```

## Data Flow Examples

### Example 1: Daily Summary Request

```
User: "Summarize my day"
   ↓
Frontend sends POST /api/task
   ↓
Task Manager Agent receives request
   ↓
   ├→ Calendar Agent fetches events
   ├→ Email Agent fetches unread emails
   └→ Summarizer Agent combines data
   ↓
Response sent to frontend
   ↓
UI displays formatted summary
```

### Example 2: Calendar Check

```
User: "What's on my calendar today?"
   ↓
Frontend sends POST /api/task
   ↓
Task Manager routes to Calendar Agent
   ↓
Calendar Agent calls Google Calendar API
   ↓
Events returned and formatted
   ↓
Response sent to frontend
   ↓
UI displays event list
```

## Authentication Flow

```
1. User clicks "Sign in with Google"
   ↓
2. Frontend calls GET /auth/login
   ↓
3. Backend generates OAuth URL
   ↓
4. User redirected to Google OAuth
   ↓
5. User authorizes (grants permissions)
   ↓
6. Google redirects to /auth/callback?code=...
   ↓
7. Backend exchanges code for credentials
   ↓
8. Credentials stored and sent to agents
   ↓
9. User redirected to frontend
   ↓
10. Frontend updates authentication state
```

## Design Decisions

### Why Multi-Agent Architecture?

**Separation of Concerns:**
- Each agent has a single responsibility
- Easier to test and maintain
- Can be developed independently

**Scalability:**
- Easy to add new agents (e.g., Slack agent, Notion agent)
- Agents can be parallelized in future
- Modular replacement of components

**Extensibility:**
- New capabilities by adding agents
- No need to modify existing agents
- Clear interfaces between components

### Why FastAPI for Backend?

**Modern Python Framework:**
- Automatic API documentation (OpenAPI/Swagger)
- Built-in data validation (Pydantic)
- Async support for better performance
- Type hints for better code quality

**Developer Experience:**
- Fast development
- Excellent documentation
- Growing ecosystem

### Why React for Frontend?

**Component-Based:**
- Reusable UI components
- Easy to maintain and extend
- Large ecosystem of libraries

**Modern Development:**
- Vite for fast builds
- Hot module replacement
- Great developer tools

### Why Gemini for AI?

**Capabilities:**
- Natural language understanding
- Context-aware summarization
- High-quality text generation

**Integration:**
- Official Python SDK
- Easy to use
- Good documentation

## Security Considerations

### Current Implementation (Development)

**OAuth 2.0:**
- Secure token-based authentication
- Limited scopes (readonly access)
- User consent required

**In-Memory Storage:**
- Credentials stored in memory
- Lost on server restart
- **Not production-ready**

### Production Recommendations

**Token Storage:**
- Use encrypted database
- Implement token refresh logic
- Secure session management

**HTTPS:**
- All communication over HTTPS
- Secure cookie flags
- HSTS headers

**API Security:**
- Rate limiting
- Input validation
- SQL injection prevention (if using DB)

**Secret Management:**
- Use environment variables
- Never commit secrets to git
- Use secret management service (AWS Secrets Manager, etc.)

## Extensibility Guide

### Adding a New Agent

1. **Create agent file:**
   ```python
   # backend/agents/new_agent.py
   class NewAgent:
       def __init__(self, credentials=None):
           self.credentials = credentials
       
       async def do_something(self):
           # Implementation
           pass
   ```

2. **Register in Task Manager:**
   ```python
   # task_manager_agent.py
   from .new_agent import NewAgent
   
   class TaskManagerAgent:
       def __init__(self):
           self.new_agent = NewAgent()
       
       async def handle_task(self, task):
           if "new task" in task:
               return await self.new_agent.do_something()
   ```

3. **Add UI component (optional):**
   ```jsx
   // QuickActions.jsx
   { label: '🆕 New Action', value: 'Do new task' }
   ```

### Adding a New API Endpoint

```python
# server.py
@app.get("/api/new-endpoint")
async def new_endpoint():
    if 'default' not in user_credentials:
        raise HTTPException(status_code=401)
    
    result = await task_manager.new_agent.do_something()
    return result
```

## Performance Considerations

### Current Performance

**Response Times:**
- Authentication: ~2-3 seconds (OAuth flow)
- Calendar fetch: ~1-2 seconds
- Email fetch: ~1-3 seconds (depends on count)
- AI summarization: ~2-5 seconds

### Optimization Opportunities

**Caching:**
- Cache calendar events (short TTL)
- Cache email summaries
- Reduce API calls

**Parallel Processing:**
- Fetch calendar and emails in parallel
- Use asyncio.gather()

**Pagination:**
- Limit email fetch count
- Implement pagination for large datasets

**WebSocket:**
- Real-time updates
- Streaming AI responses

## Monitoring and Logging

### Current Logging

**FastAPI Logs:**
- Automatic request/response logging
- Error stack traces
- Uvicorn access logs

**Frontend Logs:**
- Console.log for debugging
- Network tab for API calls

### Production Logging Recommendations

**Structured Logging:**
- JSON format
- Log levels (DEBUG, INFO, ERROR)
- Request IDs for tracing

**Monitoring:**
- Application performance monitoring (APM)
- Error tracking (Sentry, etc.)
- Metrics (response times, error rates)

## Testing Strategy

### Current State
- Manual testing
- No automated tests

### Recommended Testing

**Backend Tests:**
```python
# tests/test_calendar_agent.py
async def test_get_todays_events():
    agent = CalendarAgent(mock_credentials)
    result = await agent.get_todays_events()
    assert result['success'] == True
```

**Frontend Tests:**
```javascript
// tests/ChatInterface.test.jsx
test('renders chat interface', () => {
    render(<ChatInterface />)
    expect(screen.getByPlaceholderText(/ask me anything/i))
})
```

## Future Architecture Improvements

1. **Microservices:** Split agents into separate services
2. **Message Queue:** Use RabbitMQ/Kafka for agent communication
3. **Database:** Persistent storage for chat history
4. **Caching Layer:** Redis for performance
5. **Load Balancing:** Handle multiple users
6. **Container Orchestration:** Kubernetes for deployment

---

This architecture provides a solid foundation for a personal assistant system while remaining extensible and maintainable.

