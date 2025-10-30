"""
Summarizer Agent - Uses Gemini model to summarize information
"""

import os
import google.generativeai as genai
from typing import List, Dict


class SummarizerAgent:
    """Agent responsible for summarizing information using Gemini"""
    
    def __init__(self, api_key=None):
        if api_key:
            genai.configure(api_key=api_key)
        elif os.getenv('GOOGLE_API_KEY'):
            genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))
        
        self.model = genai.GenerativeModel('gemini-1.5-flash')
    
    async def summarize_day(self, calendar_events: List[Dict], emails: List[Dict]) -> Dict:
        """
        Create a comprehensive summary of the user's day
        """
        # Prepare calendar summary
        calendar_text = self._format_calendar_events(calendar_events)
        
        # Prepare email summary
        email_text = self._format_emails(emails)
        
        # Create prompt
        prompt = f"""
You are a helpful personal assistant. Summarize the user's day in a friendly, concise manner.

**Calendar Events:**
{calendar_text}

**Unread Emails:**
{email_text}

Please provide:
1. A brief overview of today's schedule
2. Key highlights from unread emails
3. Any urgent items that need attention
4. Overall tone: friendly and conversational

Keep the summary concise but informative.
"""
        
        try:
            response = self.model.generate_content(prompt)
            
            return {
                "success": True,
                "summary": response.text,
                "calendar_count": len(calendar_events),
                "email_count": len(emails)
            }
        except Exception as e:
            return {
                "error": f"Failed to generate summary: {str(e)}"
            }
    
    async def summarize_emails(self, emails: List[Dict]) -> Dict:
        """
        Summarize a list of emails
        """
        email_text = self._format_emails(emails)
        
        prompt = f"""
Summarize the following emails in a concise, organized manner. 
Group by sender if multiple emails are from the same person.
Highlight any urgent or important items.

**Emails:**
{email_text}

Provide a clear, actionable summary.
"""
        
        try:
            response = self.model.generate_content(prompt)
            
            return {
                "success": True,
                "summary": response.text,
                "email_count": len(emails)
            }
        except Exception as e:
            return {
                "error": f"Failed to summarize emails: {str(e)}"
            }
    
    async def draft_reply(self, email: Dict, instructions: str = "") -> Dict:
        """
        Draft a reply to an email
        """
        prompt = f"""
Draft a professional email reply to the following email:

**From:** {email.get('from', 'Unknown')}
**Subject:** {email.get('subject', 'No Subject')}
**Content:**
{email.get('body', email.get('snippet', ''))}

{f"**Additional Instructions:** {instructions}" if instructions else ""}

Provide a well-written, professional response. Include a subject line.
"""
        
        try:
            response = self.model.generate_content(prompt)
            
            return {
                "success": True,
                "draft": response.text
            }
        except Exception as e:
            return {
                "error": f"Failed to draft reply: {str(e)}"
            }
    
    def _format_calendar_events(self, events: List[Dict]) -> str:
        """Format calendar events for the prompt"""
        if not events:
            return "No events scheduled for today."
        
        formatted = []
        for event in events:
            location_text = f" ({event.get('location')})" if event.get('location') != 'No location' else ''
            formatted.append(
                f"- {event.get('summary', 'No title')} at {event.get('start', 'Unknown time')}{location_text}"
            )
        
        return "\n".join(formatted)
    
    def _format_emails(self, emails: List[Dict]) -> str:
        """Format emails for the prompt"""
        if not emails:
            return "No unread emails."
        
        formatted = []
        for i, email in enumerate(emails, 1):
            formatted.append(
                f"{i}. From: {email.get('from', 'Unknown')}\n"
                f"   Subject: {email.get('subject', 'No Subject')}\n"
                f"   Preview: {email.get('snippet', 'No preview')[:200]}"
            )
        
        return "\n\n".join(formatted)

