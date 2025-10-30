"""
Email Agent - Fetches unread emails from Gmail API
"""

import base64
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError


class EmailAgent:
    """Agent responsible for fetching and managing emails"""
    
    def __init__(self, credentials=None):
        self.credentials = credentials
        self.service = None
        if credentials:
            self.service = build('gmail', 'v1', credentials=credentials)
    
    def set_credentials(self, credentials):
        """Set OAuth credentials for the agent"""
        self.credentials = credentials
        self.service = build('gmail', 'v1', credentials=credentials)
    
    async def get_unread_emails(self, max_results=10):
        """
        Fetch unread emails from Gmail
        Returns: List of email dictionaries
        """
        if not self.service:
            return {"error": "Gmail service not initialized. Please authenticate first."}
        
        try:
            # Get unread messages
            results = self.service.users().messages().list(
                userId='me',
                q='is:unread',
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            
            if not messages:
                return {
                    "success": True,
                    "emails": [],
                    "count": 0,
                    "message": "No unread emails"
                }
            
            # Fetch details for each message
            emails = []
            for message in messages:
                msg = self.service.users().messages().get(
                    userId='me',
                    id=message['id'],
                    format='full'
                ).execute()
                
                # Extract headers
                headers = msg['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
                sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')
                date = next((h['value'] for h in headers if h['name'] == 'Date'), 'Unknown')
                
                # Extract body
                body = self._get_email_body(msg['payload'])
                
                emails.append({
                    'id': message['id'],
                    'subject': subject,
                    'from': sender,
                    'date': date,
                    'snippet': msg.get('snippet', ''),
                    'body': body[:500] if body else msg.get('snippet', '')  # Limit body length
                })
            
            return {
                "success": True,
                "emails": emails,
                "count": len(emails)
            }
            
        except HttpError as error:
            return {"error": f"An error occurred: {error}"}
    
    def _get_email_body(self, payload):
        """Extract email body from payload"""
        if 'body' in payload and 'data' in payload['body']:
            return base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')
        
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    if 'data' in part['body']:
                        return base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                elif 'parts' in part:
                    # Recursive search
                    body = self._get_email_body(part)
                    if body:
                        return body
        
        return ""
    
    async def get_recent_emails(self, max_results=20):
        """
        Fetch recent emails (both read and unread)
        """
        if not self.service:
            return {"error": "Gmail service not initialized. Please authenticate first."}
        
        try:
            results = self.service.users().messages().list(
                userId='me',
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            
            emails = []
            for message in messages[:max_results]:
                msg = self.service.users().messages().get(
                    userId='me',
                    id=message['id'],
                    format='metadata',
                    metadataHeaders=['Subject', 'From', 'Date']
                ).execute()
                
                headers = msg['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
                sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')
                date = next((h['value'] for h in headers if h['name'] == 'Date'), 'Unknown')
                
                emails.append({
                    'id': message['id'],
                    'subject': subject,
                    'from': sender,
                    'date': date,
                    'snippet': msg.get('snippet', '')
                })
            
            return {
                "success": True,
                "emails": emails,
                "count": len(emails)
            }
            
        except HttpError as error:
            return {"error": f"An error occurred: {error}"}
    
    async def get_emails_by_date(self, days_back=30, max_results=100):
        """
        Fetch emails from the last N days with full body content
        """
        if not self.service:
            return {"error": "Gmail service not initialized. Please authenticate first."}
        
        try:
            from datetime import datetime, timedelta
            
            # Calculate date range
            after_date = datetime.now() - timedelta(days=days_back)
            after_str = after_date.strftime('%Y/%m/%d')
            
            # Search query
            query = f'after:{after_str}'
            
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=max_results
            ).execute()
            
            messages = results.get('messages', [])
            
            if not messages:
                return {
                    "success": True,
                    "emails": [],
                    "count": 0,
                    "message": f"No emails found in the last {days_back} days"
                }
            
            # Fetch details for each message
            emails = []
            for message in messages:
                msg = self.service.users().messages().get(
                    userId='me',
                    id=message['id'],
                    format='full'
                ).execute()
                
                # Extract headers
                headers = msg['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
                sender = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')
                date = next((h['value'] for h in headers if h['name'] == 'Date'), 'Unknown')
                
                # Extract body
                body = self._get_email_body(msg['payload'])
                
                emails.append({
                    'id': message['id'],
                    'subject': subject,
                    'from': sender,
                    'date': date,
                    'snippet': msg.get('snippet', ''),
                    'body': body[:1000] if body else msg.get('snippet', '')  # Limit body length
                })
            
            return {
                "success": True,
                "emails": emails,
                "count": len(emails),
                "days_back": days_back
            }
            
        except HttpError as error:
            return {"error": f"An error occurred: {error}"}

