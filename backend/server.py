"""
FastAPI Server - Backend API for the Personal Assistant
"""

import os
import json
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel
from typing import Optional, Dict, Any
from dotenv import load_dotenv
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from agents.task_manager_agent import TaskManagerAgent

# Load environment variables
load_dotenv()

app = FastAPI(title="WakeMeUp Personal Assistant API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# OAuth configuration
SCOPES = [
    'https://www.googleapis.com/auth/calendar.readonly',
    'https://www.googleapis.com/auth/gmail.readonly'
]

# Store credentials temporarily (in production, use a database)
user_credentials = {}

# Initialize Task Manager
task_manager = TaskManagerAgent(api_key=os.getenv('GOOGLE_API_KEY'))


class TaskRequest(BaseModel):
    task: str
    params: Optional[Dict[str, Any]] = None


class DraftReplyRequest(BaseModel):
    email: Dict[str, Any]
    instructions: Optional[str] = ""


@app.get("/")
async def root():
    return {
        "message": "WakeMeUp Personal Assistant API",
        "status": "running",
        "endpoints": {
            "auth": "/auth/login",
            "task": "/api/task",
            "status": "/api/status"
        }
    }


@app.get("/api/status")
async def get_status():
    """Check authentication status"""
    is_authenticated = len(user_credentials) > 0
    return {
        "authenticated": is_authenticated,
        "message": "User is authenticated" if is_authenticated else "User needs to authenticate"
    }


@app.get("/auth/login")
async def login():
    """Initiate OAuth flow"""
    try:
        # Create flow instance
        flow = Flow.from_client_config(
            {
                "web": {
                    "client_id": os.getenv('GOOGLE_CLIENT_ID'),
                    "client_secret": os.getenv('GOOGLE_CLIENT_SECRET'),
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                    "redirect_uris": ["http://localhost:8000/auth/callback"]
                }
            },
            scopes=SCOPES
        )
        
        flow.redirect_uri = "http://localhost:8000/auth/callback"
        
        authorization_url, state = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true',
            prompt='consent'
        )
        
        # Store state for verification (in production, use session storage)
        app.state.oauth_state = state
        
        return {"auth_url": authorization_url}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to initiate OAuth: {str(e)}")


@app.get("/auth/callback")
async def auth_callback(request: Request):
    """Handle OAuth callback"""
    try:
        # Get authorization code
        code = request.query_params.get('code')
        
        if not code:
            raise HTTPException(status_code=400, detail="No authorization code received")
        
        # Exchange code for credentials
        flow = Flow.from_client_config(
            {
                "web": {
                    "client_id": os.getenv('GOOGLE_CLIENT_ID'),
                    "client_secret": os.getenv('GOOGLE_CLIENT_SECRET'),
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                    "redirect_uris": ["http://localhost:8000/auth/callback"]
                }
            },
            scopes=SCOPES
        )
        
        flow.redirect_uri = "http://localhost:8000/auth/callback"
        flow.fetch_token(code=code)
        
        credentials = flow.credentials
        
        # Store credentials
        user_credentials['default'] = credentials
        
        # Set credentials for task manager
        task_manager.set_credentials(credentials)
        
        # Redirect to frontend
        return RedirectResponse(url="http://localhost:3000?auth=success")
        
    except Exception as e:
        return RedirectResponse(url=f"http://localhost:3000?auth=error&message={str(e)}")


@app.post("/api/task")
async def handle_task(task_request: TaskRequest):
    """Handle task requests from frontend"""
    # Check if user is authenticated
    if 'default' not in user_credentials:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated. Please login first."
        )
    
    try:
        # Process task
        result = await task_manager.handle_task(
            task_request.task,
            task_request.params
        )
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Task failed: {str(e)}")


@app.get("/api/calendar/today")
async def get_todays_calendar():
    """Get today's calendar events"""
    if 'default' not in user_credentials:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        result = await task_manager.calendar_agent.get_todays_events()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/emails/unread")
async def get_unread_emails(max_results: int = 10):
    """Get unread emails"""
    if 'default' not in user_credentials:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        result = await task_manager.email_agent.get_unread_emails(max_results)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/draft-reply")
async def draft_reply(request: DraftReplyRequest):
    """Draft a reply to an email"""
    if 'default' not in user_credentials:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        result = await task_manager.summarizer_agent.draft_reply(
            request.email,
            request.instructions
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/feedback")
async def submit_feedback(request: Request):
    """Submit feedback on classification accuracy"""
    if 'default' not in user_credentials:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        data = await request.json()
        email_id = data.get('email_id')
        correct_company = data.get('company')
        correct_status = data.get('status')
        is_correct = data.get('is_correct', False)
        
        # TODO: Store feedback in database for learning
        # For now, just acknowledge
        print(f"Feedback received: {email_id} - {correct_company} - {correct_status} - {'✓' if is_correct else '✗'}")
        
        return {
            "success": True,
            "message": "Feedback received. Thank you for helping improve the system!"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv('PORT', 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

