"""
Task Manager Agent - Orchestrates all other agents to handle user requests
"""

from typing import Dict, Any
from .calendar_agent import CalendarAgent
from .email_agent import EmailAgent
from .summarizer_agent import SummarizerAgent
from .job_tracker_agent import JobTrackerAgent


class TaskManagerAgent:
    """
    Main orchestrator agent that manages task flow and coordinates other agents
    """
    
    def __init__(self, api_key=None):
        self.calendar_agent = CalendarAgent()
        self.email_agent = EmailAgent()
        self.summarizer_agent = SummarizerAgent(api_key=api_key)
        self.job_tracker_agent = JobTrackerAgent()
    
    def set_credentials(self, credentials):
        """Set Google OAuth credentials for all agents"""
        self.calendar_agent.set_credentials(credentials)
        self.email_agent.set_credentials(credentials)
        self.job_tracker_agent.set_email_agent(self.email_agent)
        self.job_tracker_agent.set_summarizer_agent(self.summarizer_agent)
    
    async def handle_task(self, task: str, params: Dict[str, Any] = None) -> Dict:
        """
        Handle different types of tasks by routing to appropriate agents
        """
        task = task.lower().strip()
        params = params or {}
        
        # Task routing - JOB TRACKING (NEW PRIMARY FEATURE)
        if "job" in task or "application" in task or "interview" in task:
            days_back = params.get('days_back', 30)
            return await self.job_tracker_agent.track_applications(days_back)
        
        elif "summarize my day" in task or "daily summary" in task:
            return await self.summarize_day()
        
        elif "calendar" in task or "events" in task or "schedule" in task:
            if "upcoming" in task or "week" in task:
                days = params.get('days', 7)
                return await self.calendar_agent.get_upcoming_events(days)
            else:
                return await self.calendar_agent.get_todays_events()
        
        elif "email" in task or "inbox" in task:
            if "unread" in task:
                max_results = params.get('max_results', 10)
                return await self.email_agent.get_unread_emails(max_results)
            elif "summarize" in task:
                emails_data = await self.email_agent.get_unread_emails(10)
                if emails_data.get('success'):
                    return await self.summarizer_agent.summarize_emails(emails_data['emails'])
                return emails_data
            else:
                max_results = params.get('max_results', 20)
                return await self.email_agent.get_recent_emails(max_results)
        
        elif "draft" in task or "reply" in task:
            # For drafting replies, we need email context
            email = params.get('email')
            instructions = params.get('instructions', '')
            if email:
                return await self.summarizer_agent.draft_reply(email, instructions)
            else:
                return {"error": "No email provided for drafting reply"}
        
        else:
            # Default: try to provide a helpful response
            return {
                "error": "Unknown task. Try: 'Track my job applications', 'Summarize my day', 'Show calendar'"
            }
    
    async def summarize_day(self) -> Dict:
        """
        Comprehensive daily summary combining calendar and emails
        """
        # Fetch calendar events
        calendar_result = await self.calendar_agent.get_todays_events()
        
        # Fetch unread emails
        email_result = await self.email_agent.get_unread_emails(10)
        
        # Check for errors
        if "error" in calendar_result and "error" in email_result:
            return {
                "error": "Failed to fetch both calendar and email data",
                "calendar_error": calendar_result.get("error"),
                "email_error": email_result.get("error")
            }
        
        # Get events and emails (even if one failed)
        events = calendar_result.get('events', []) if calendar_result.get('success') else []
        emails = email_result.get('emails', []) if email_result.get('success') else []
        
        # Generate summary
        summary_result = await self.summarizer_agent.summarize_day(events, emails)
        
        # Combine all data
        return {
            "success": summary_result.get('success', False),
            "summary": summary_result.get('summary'),
            "calendar": {
                "events": events,
                "count": len(events)
            },
            "emails": {
                "emails": emails,
                "count": len(emails)
            },
            "errors": {
                "calendar": calendar_result.get("error"),
                "email": email_result.get("error")
            } if ("error" in calendar_result or "error" in email_result) else None
        }

