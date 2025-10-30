"""
Job Application Tracker Agent - Finds and categorizes job application emails
"""

import re
from datetime import datetime, timedelta
from typing import List, Dict
from email.utils import parsedate_to_datetime


class JobTrackerAgent:
    """Agent responsible for tracking job applications from emails"""
    
    # Keywords for different application statuses (improved)
    KEYWORDS = {
        'applied': [
            'application received', 'application submitted', 'we received your application',
            'thank you for applying', 'application confirmation', 'successfully applied',
            'we have received your', 'your application for', 'application is being reviewed'
        ],
        'rejected': [
            'unfortunately', 'not moving forward', 'will not be moving forward',
            'other candidates', 'not selected', 'not chosen', 'position has been filled',
            'we regret', 'application unsuccessful', 'not advance', 'decided to pursue',
            'other applicants', 'not be progressing', 'chosen to move forward with other',
            'different direction', 'not the right fit', 'better suited', 'unsuccessful in your',
            'decline your application', 'pursuing other candidates', 'have to pass'
        ],
        'interview': [
            'interview', 'schedule a call', 'next steps', 'would like to speak',
            'phone screen', 'video call', 'meeting invitation', 'calendly',
            'available for a chat', 'discuss your application', 'invite you',
            'set up a time', 'schedule time', 'arrange a call', 'speak with you',
            'meet with', 'connect with you', 'chat about', 'zoom', 'teams meeting'
        ],
        'offer': [
            'offer', 'congratulations', 'pleased to offer', 'job offer',
            'we would like to extend', 'offer letter', 'offer of employment',
            'delighted to offer', 'happy to extend'
        ],
        'assessment': [
            'assessment', 'coding challenge', 'take-home', 'technical test',
            'complete the following', 'hackerrank', 'codility', 'coderpad',
            'coding exercise', 'technical assignment', 'programming challenge'
        ]
    }
    
    # Common job board domains and recruiting platforms
    JOB_DOMAINS = [
        'linkedin.com', 'indeed.com', 'glassdoor.com', 'lever.co',
        'greenhouse.io', 'workday.com', 'myworkdayjobs.com',
        'jobs.lever.co', 'boards.greenhouse.io', 'applytojob.com',
        'bamboohr.com', 'icims.com', 'jobvite.com', 'smartrecruiters.com',
        'taleo.net', 'breezy.hr', 'jazz.co', 'ashbyhq.com',
        'recruitee.com', 'greenhouse-mail.io', 'lever-mail.io',
        'hirevue.com', 'hirevue.net'  # Video interview platforms
    ]
    
    # Platform names that should NOT be company names
    PLATFORM_NAMES = [
        'hirevue', 'greenhouse', 'lever', 'workday', 'bamboohr',
        'icims', 'jobvite', 'smartrecruiters', 'taleo', 'linkedin',
        'indeed', 'glassdoor', 'breezy', 'jazz', 'ashby', 'recruitee'
    ]
    
    def __init__(self, email_agent=None, summarizer_agent=None):
        self.email_agent = email_agent
        self.summarizer_agent = summarizer_agent
    
    def set_email_agent(self, email_agent):
        """Set the email agent for fetching emails"""
        self.email_agent = email_agent
    
    def set_summarizer_agent(self, summarizer_agent):
        """Set the summarizer agent for LLM parsing"""
        self.summarizer_agent = summarizer_agent
    
    async def track_applications(self, days_back=30, use_llm=True):
        """
        Track all job applications from the last N days
        Returns organized data by company and status
        """
        if not self.email_agent:
            return {"error": "Email agent not initialized"}
        
        # Fetch emails from last month
        emails_result = await self.email_agent.get_emails_by_date(days_back)
        
        if not emails_result.get('success'):
            return emails_result
        
        emails = emails_result.get('emails', [])
        
        # Filter and categorize job-related emails
        job_emails = []
        for email in emails:
            # Try keyword-based first
            category = self._categorize_email(email)
            company = self._extract_company(email)
            
            # If LLM available and email looks job-related, use it for better parsing
            if use_llm and category and self.summarizer_agent:
                llm_result = await self._parse_email_with_llm(email)
                if llm_result:
                    # Use LLM results if they're more confident
                    if llm_result.get('company') and llm_result['company'] != 'Unknown Company':
                        company = llm_result['company']
                    if llm_result.get('category'):
                        category = llm_result['category']
            
            if category:
                job_emails.append({
                    **email,
                    'category': category,
                    'company': company,
                    'verified': False  # User hasn't verified yet
                })
        
        # Organize by company
        by_company = self._organize_by_company(job_emails)
        
        return {
            'success': True,
            'total_applications': len(job_emails),
            'companies': by_company,
            'summary': self._generate_summary(by_company),
            'raw_emails': job_emails  # Include for feedback
        }
    
    async def _parse_email_with_llm(self, email):
        """
        Use Gemini LLM to parse email for company and status
        Returns: {'company': str, 'category': str} or None
        """
        if not self.summarizer_agent:
            return None
        
        subject = email.get('subject', '')
        body = email.get('body', email.get('snippet', ''))[:1000]  # Limit to 1000 chars
        sender = email.get('from', '')
        
        prompt = f"""Analyze this email and determine if it's a job application email. If yes, extract:
1. Company name (just the company, not "Inc", "LLC", etc.)
2. Status: one of: applied, interview, assessment, offer, rejected

Email Details:
Subject: {subject}
From: {sender}
Body: {body}

Response format (JSON):
{{
    "is_job_email": true/false,
    "company": "Company Name" or null,
    "status": "applied/interview/assessment/offer/rejected" or null,
    "confidence": 0-100
}}

Only respond with the JSON object, nothing else."""

        try:
            import google.generativeai as genai
            response = self.summarizer_agent.model.generate_content(prompt)
            result_text = response.text.strip()
            
            # Extract JSON from response
            import json
            if '```json' in result_text:
                result_text = result_text.split('```json')[1].split('```')[0]
            elif '```' in result_text:
                result_text = result_text.split('```')[1].split('```')[0]
            
            result = json.loads(result_text)
            
            if result.get('is_job_email') and result.get('confidence', 0) > 60:
                return {
                    'company': result.get('company'),
                    'category': result.get('status')
                }
        except Exception as e:
            # Fallback to keyword-based if LLM fails
            print(f"LLM parsing failed: {e}")
            return None
        
        return None
    
    def _categorize_email(self, email):
        """
        Determine if email is job-related and what category
        Returns: 'applied', 'interview', 'rejected', 'offer', 'assessment', or None
        """
        subject = email.get('subject', '').lower()
        body = email.get('body', email.get('snippet', '')).lower()
        sender = email.get('from', '').lower()
        
        # Filter out newsletters and promotional emails
        spam_keywords = ['unsubscribe', 'newsletter', 'daily digest', 'job alert', 
                        'recommended jobs', 'jobs you might like', 'new jobs for',
                        'marketing', 'promotional', 'advertisement']
        text_check = subject + ' ' + body
        for spam in spam_keywords:
            if spam in text_check:
                return None  # Skip these
        
        # Check if from job board or contains job keywords
        is_job_related = False
        
        # Check sender domain
        for domain in self.JOB_DOMAINS:
            if domain in sender:
                is_job_related = True
                break
        
        # Check for job keywords in subject (weighted more heavily)
        subject_keywords = ['application', 'position', 'role', 'candidate', 'hiring', 
                           'recruitment', 'interview', 'offer', 'opportunity']
        for keyword in subject_keywords:
            if keyword in subject:
                is_job_related = True
                break
        
        # Also check body but require stronger signals
        if not is_job_related:
            body_keywords = ['your application for', 'applied for the', 'position of',
                           'thank you for applying', 'regarding your application']
            for keyword in body_keywords:
                if keyword in body:
                    is_job_related = True
                    break
        
        if not is_job_related:
            return None
        
        # Categorize by status (order matters - check specific ones first)
        text = subject + ' ' + body
        
        # Check for REJECTION first (most important to catch)
        rejection_count = sum(1 for keyword in self.KEYWORDS['rejected'] if keyword in text)
        if rejection_count >= 1:  # Even one rejection keyword is strong signal
            # Double check it's not about "unfortunately we can't schedule" which might be interview
            if 'interview' not in text or rejection_count >= 2:
                return 'rejected'
        
        # Check for offer (very specific)
        offer_count = sum(1 for keyword in self.KEYWORDS['offer'] if keyword in text)
        if offer_count >= 1:
            return 'offer'
        
        # Check for interview (multiple signals)
        interview_count = sum(1 for keyword in self.KEYWORDS['interview'] if keyword in text)
        if interview_count >= 1:
            return 'interview'
        
        # Check for assessment
        assessment_count = sum(1 for keyword in self.KEYWORDS['assessment'] if keyword in text)
        if assessment_count >= 1:
            return 'assessment'
        
        # Check for application confirmation
        applied_count = sum(1 for keyword in self.KEYWORDS['applied'] if keyword in text)
        if applied_count >= 1:
            return 'applied'
        
        # If job-related but no specific category, assume applied
        return 'applied'
    
    def _extract_company(self, email):
        """
        Extract company name from email - IMPROVED
        """
        sender = email.get('from', '')
        subject = email.get('subject', '')
        body = email.get('body', email.get('snippet', ''))
        
        # Check if sender is a platform (HireVue, Greenhouse, etc.)
        is_platform_sender = any(platform in sender.lower() for platform in self.PLATFORM_NAMES)
        
        # PRIORITY 0: If platform sender, look for "on behalf of" or "invited by" patterns first
        if is_platform_sender:
            platform_patterns = [
                r'(?:on behalf of|invited (?:by|you to interview with)|video interview (?:with|for)) ([A-Z][A-Za-z0-9\s&\.]{2,40}?)(?:\.|,|\s+to|\s+for|$)',
                r'([A-Z][A-Za-z0-9\s&\.]{2,40}?) (?:has invited you|would like you to complete|invites you)',
                r'complete (?:a|your|an) (?:video )?interview for ([A-Z][A-Za-z0-9\s&\.]{2,40}?)(?:\.|,|$)',
            ]
            
            combined_text = subject + ' ' + body
            for pattern in platform_patterns:
                match = re.search(pattern, combined_text, re.IGNORECASE)
                if match:
                    company = match.group(1).strip()
                    company = self._clean_company_name(company)
                    if self._is_valid_company_name(company) and not self._is_platform_name(company):
                        return company
        
        # PRIORITY 1: Extract from subject line (most reliable)
        subject_patterns = [
            r'your application (?:to|at|with) ([A-Z][A-Za-z0-9\s&\.]+?)(?:\s+for|\s+as|\s+-|$)',
            r'([A-Z][A-Za-z0-9\s&\.]{2,40}?) (?:application|interview|position|role|opportunity)',
            r'interview (?:at|with|for) ([A-Z][A-Za-z0-9\s&\.]{2,40}?)(?:\s+for|\s+as|\s+-|$)',
            r'position (?:at|with) ([A-Z][A-Za-z0-9\s&\.]{2,40}?)(?:\s+for|\s+as|\s+-|$)',
            r'opportunity (?:at|with) ([A-Z][A-Za-z0-9\s&\.]{2,40}?)(?:\s+for|\s+as|\s+-|$)',
        ]
        
        for pattern in subject_patterns:
            match = re.search(pattern, subject)
            if match:
                company = match.group(1).strip()
                company = self._clean_company_name(company)
                if self._is_valid_company_name(company) and not self._is_platform_name(company):
                    return company
        
        # PRIORITY 2: Extract from sender name (before email address)
        # Format: "Company Name <email@company.com>" or "Recruiter at Company <email>"
        sender_patterns = [
            r'^([A-Z][A-Za-z0-9\s&\.]{2,40}?)\s*<',  # "Company Name <email>"
            r'(?:at|from)\s+([A-Z][A-Za-z0-9\s&\.]{2,40}?)\s*<',  # "Recruiter at Company <email>"
        ]
        
        for pattern in sender_patterns:
            match = re.search(pattern, sender)
            if match:
                company = match.group(1).strip()
                company = self._clean_company_name(company)
                if self._is_valid_company_name(company):
                    return company
        
        # PRIORITY 3: Extract from body text
        body_patterns = [
            r'(?:joining|join)\s+(?:the\s+)?([A-Z][A-Za-z0-9\s&\.]{2,40}?)\s+team',
            r'(?:work|working)\s+(?:at|with)\s+([A-Z][A-Za-z0-9\s&\.]{2,40}?)(?:\s+is|\s+as|\.)',
            r'welcome to ([A-Z][A-Za-z0-9\s&\.]{2,40}?)(?:\'s|\s+team|!)',
        ]
        
        for pattern in body_patterns:
            match = re.search(pattern, body[:500])  # Check first 500 chars
            if match:
                company = match.group(1).strip()
                company = self._clean_company_name(company)
                if self._is_valid_company_name(company):
                    return company
        
        # PRIORITY 4: Extract from email domain
        email_match = re.search(r'@([a-zA-Z0-9-]+)\.(?:com|io|net|org|co)', sender)
        if email_match:
            domain = email_match.group(1)
            # Skip common job boards
            job_boards = ['linkedin', 'indeed', 'greenhouse', 'lever', 'workday', 
                         'myworkday', 'applytojob', 'bamboohr', 'icims']
            if domain.lower() not in job_boards:
                company = domain.replace('-', ' ').replace('_', ' ')
                company = ' '.join(word.capitalize() for word in company.split())
                return company
        
        return 'Unknown Company'
    
    def _clean_company_name(self, company):
        """Clean up extracted company name"""
        # Remove common noise words
        noise_words = [
            r'\b(team|careers|recruiting|talent|hr|hiring|recruitment|jobs?)\b',
            r'\b(the|a|an)\b',
            r'\b(at|via|from|by)\b',
        ]
        for pattern in noise_words:
            company = re.sub(pattern, '', company, flags=re.IGNORECASE)
        
        # Remove extra whitespace and punctuation
        company = re.sub(r'\s+', ' ', company).strip()
        company = company.strip(' -|,.;:')
        
        return company
    
    def _is_valid_company_name(self, company):
        """Check if extracted name looks like a valid company"""
        if not company or len(company) < 2:
            return False
        if len(company) > 50:  # Too long
            return False
        # Should have at least one letter
        if not re.search(r'[A-Za-z]', company):
            return False
        # Shouldn't be all lowercase (unless single word brand)
        if company.islower() and len(company.split()) > 1:
            return False
        return True
    
    def _is_platform_name(self, company):
        """Check if the name is actually a platform, not a company"""
        company_lower = company.lower()
        return any(platform in company_lower for platform in self.PLATFORM_NAMES)
    
    def _organize_by_company(self, job_emails):
        """
        Organize emails by company with status tracking - IMPROVED
        """
        companies = {}
        
        for email in job_emails:
            company = email['company']
            
            # Try to merge similar company names
            matched_company = None
            for existing_company in companies.keys():
                if self._are_similar_companies(company, existing_company):
                    matched_company = existing_company
                    break
            
            # Use matched company or create new entry
            if matched_company:
                company_key = matched_company
            else:
                company_key = company
            
            if company_key not in companies:
                companies[company_key] = {
                    'name': company_key,
                    'emails': [],
                    'status': email['category'],
                    'last_update': email.get('date', ''),
                    'has_interview': False
                }
            
            companies[company_key]['emails'].append(email)
            
            # Update status to most advanced stage (but rejected stays rejected unless offer)
            current_status = companies[company_key]['status']
            new_status = email['category']
            
            # Status priority: offer > interview > assessment > applied > rejected
            priority = {'offer': 5, 'interview': 4, 'assessment': 3, 'applied': 2, 'rejected': 1}
            
            # Special logic: if rejected, only offer can override
            if current_status == 'rejected' and new_status != 'offer':
                pass  # Keep rejected status
            elif priority.get(new_status, 0) > priority.get(current_status, 0):
                companies[company_key]['status'] = new_status
            
            if new_status == 'interview':
                companies[company_key]['has_interview'] = True
            
            # Update last_update to most recent
            if email.get('date', '') > companies[company_key]['last_update']:
                companies[company_key]['last_update'] = email.get('date', '')
        
        # Convert to list and sort by status priority then date
        company_list = list(companies.values())
        
        # Sort by: offers first, then interviews, then by date
        status_sort_priority = {'offer': 0, 'interview': 1, 'assessment': 2, 'applied': 3, 'rejected': 4}
        company_list.sort(key=lambda x: (status_sort_priority.get(x['status'], 5), x['last_update']), reverse=False)
        company_list.sort(key=lambda x: status_sort_priority.get(x['status'], 5))
        
        return company_list
    
    def _are_similar_companies(self, name1, name2):
        """Check if two company names are similar (for merging)"""
        # Normalize
        n1 = name1.lower().strip()
        n2 = name2.lower().strip()
        
        # Exact match
        if n1 == n2:
            return True
        
        # One contains the other (e.g., "Google" and "Google LLC")
        if n1 in n2 or n2 in n1:
            return True
        
        # Remove common suffixes and compare
        suffixes = [' inc', ' llc', ' ltd', ' corp', ' corporation', ' company', ' co']
        n1_clean = n1
        n2_clean = n2
        for suffix in suffixes:
            n1_clean = n1_clean.replace(suffix, '')
            n2_clean = n2_clean.replace(suffix, '')
        
        if n1_clean == n2_clean:
            return True
        
        return False
    
    def _generate_summary(self, companies):
        """
        Generate a summary of application statuses
        """
        status_counts = {
            'applied': 0,
            'interview': 0,
            'assessment': 0,
            'offer': 0,
            'rejected': 0
        }
        
        for company in companies:
            status = company['status']
            status_counts[status] = status_counts.get(status, 0) + 1
        
        return status_counts
    
    def extract_interview_details(self, email):
        """
        Extract interview date/time from email for calendar creation
        Returns: dict with date, time, and details or None
        """
        body = email.get('body', email.get('snippet', ''))
        
        # Look for common date/time patterns
        # This is a simplified version - in production, use a proper date parser
        
        # Pattern: "Monday, January 15th at 2:00 PM"
        date_patterns = [
            r'(\w+day),?\s+(\w+)\s+(\d{1,2})(?:st|nd|rd|th)?\s+at\s+(\d{1,2}:\d{2}\s*(?:AM|PM)?)',
            r'(\d{1,2}/\d{1,2}/\d{4})\s+at\s+(\d{1,2}:\d{2}\s*(?:AM|PM)?)',
        ]
        
        for pattern in date_patterns:
            match = re.search(pattern, body, re.IGNORECASE)
            if match:
                return {
                    'found': True,
                    'text': match.group(0),
                    'company': email.get('company'),
                    'subject': email.get('subject')
                }
        
        # Look for calendar links
        calendar_links = re.findall(r'(https?://(?:calendly|calendar\.google)\.com/[^\s]+)', body)
        if calendar_links:
            return {
                'found': True,
                'calendar_link': calendar_links[0],
                'company': email.get('company'),
                'subject': email.get('subject')
            }
        
        return None

