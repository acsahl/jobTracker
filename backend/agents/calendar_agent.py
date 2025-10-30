"""
Calendar Agent - Fetches calendar events from Google Calendar API
"""

import os
from datetime import datetime, timedelta
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


class CalendarAgent:
    """Agent responsible for fetching calendar events"""
    
    def __init__(self, credentials=None):
        self.credentials = credentials
        self.service = None
        if credentials:
            self.service = build('calendar', 'v3', credentials=credentials)
    
    def set_credentials(self, credentials):
        """Set OAuth credentials for the agent"""
        self.credentials = credentials
        self.service = build('calendar', 'v3', credentials=credentials)
    
    async def get_todays_events(self):
        """
        Fetch today's calendar events
        Returns: List of event dictionaries
        """
        if not self.service:
            return {"error": "Calendar service not initialized. Please authenticate first."}
        
        try:
            # Get events for today
            now = datetime.utcnow()
            start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
            end_of_day = start_of_day + timedelta(days=1)
            
            events_result = self.service.events().list(
                calendarId='primary',
                timeMin=start_of_day.isoformat() + 'Z',
                timeMax=end_of_day.isoformat() + 'Z',
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            
            # Format events
            formatted_events = []
            for event in events:
                start = event['start'].get('dateTime', event['start'].get('date'))
                formatted_events.append({
                    'summary': event.get('summary', 'No title'),
                    'start': start,
                    'end': event['end'].get('dateTime', event['end'].get('date')),
                    'location': event.get('location', 'No location'),
                    'description': event.get('description', '')
                })
            
            return {
                "success": True,
                "events": formatted_events,
                "count": len(formatted_events)
            }
            
        except HttpError as error:
            return {"error": f"An error occurred: {error}"}
    
    async def get_upcoming_events(self, days=7):
        """
        Fetch upcoming events for the next N days
        """
        if not self.service:
            return {"error": "Calendar service not initialized. Please authenticate first."}
        
        try:
            now = datetime.utcnow()
            end_date = now + timedelta(days=days)
            
            events_result = self.service.events().list(
                calendarId='primary',
                timeMin=now.isoformat() + 'Z',
                timeMax=end_date.isoformat() + 'Z',
                singleEvents=True,
                orderBy='startTime'
            ).execute()
            
            events = events_result.get('items', [])
            
            formatted_events = []
            for event in events:
                start = event['start'].get('dateTime', event['start'].get('date'))
                formatted_events.append({
                    'summary': event.get('summary', 'No title'),
                    'start': start,
                    'end': event['end'].get('dateTime', event['end'].get('date')),
                    'location': event.get('location', 'No location')
                })
            
            return {
                "success": True,
                "events": formatted_events,
                "count": len(formatted_events),
                "days": days
            }
            
        except HttpError as error:
            return {"error": f"An error occurred: {error}"}

