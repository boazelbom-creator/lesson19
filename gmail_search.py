#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail Email Search and Excel Export Script
Searches for emails with subject starting with 'רמי הי' from the past 30 days
and exports the data to stage1.xlsx
"""

import os
import re
import base64
from datetime import datetime, timedelta
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from openpyxl import Workbook
from openpyxl.styles import Font
from email import message_from_string
import html

# Gmail API Scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

# Paths
CREDENTIALS_PATH = '/mnt/c/courseAI/lesson19/private/client_secret_519209961509-r25vl835ieomr4d0lm5o1nvbke2ka7p4.apps.googleusercontent.com.json'
TOKEN_PATH = '/mnt/c/courseAI/lesson19/private/token.json'
OUTPUT_FILE = '/mnt/c/courseAI/lesson19/stage1.xlsx'

def get_gmail_service():
    """Authenticate and return Gmail API service"""
    creds = None

    # Check if token.json exists
    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)

    # If credentials are invalid or don't exist, authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Refreshing expired credentials...")
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
            flow.redirect_uri = 'http://localhost'
            # Use console-based authentication for WSL
            print("\n" + "="*70)
            print("AUTHENTICATION REQUIRED")
            print("="*70)
            print("\nPlease visit this URL to authorize the application:\n")
            auth_url, _ = flow.authorization_url(prompt='consent')
            print(auth_url)
            print("\n" + "="*70)
            print("After authorizing, you will be redirected to a localhost URL.")
            print("Copy the ENTIRE URL from your browser's address bar and paste it here.")
            print("="*70 + "\n")

            code = input('Paste the full redirect URL here: ').strip()

            # Extract the code from the URL
            try:
                from urllib.parse import urlparse, parse_qs
                parsed = urlparse(code)
                auth_code = parse_qs(parsed.query)['code'][0]
                flow.fetch_token(code=auth_code)
                creds = flow.credentials
            except Exception as e:
                print(f"Error parsing URL: {e}")
                print("Please try again and paste the complete URL.")
                return None

        # Save credentials for next run
        with open(TOKEN_PATH, 'w') as token:
            token.write(creds.to_json())
        print("Credentials saved successfully!")

    return build('gmail', 'v1', credentials=creds)

def extract_first_url(text):
    """Extract the first URL from text"""
    if not text:
        return "אין קישור"

    # URL pattern - matches http:// and https:// URLs
    url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'

    # Find all URLs
    urls = re.findall(url_pattern, text)

    if urls:
        # Return the first URL
        return urls[0]

    return "אין קישור"

def get_email_body(msg):
    """Extract email body from message"""
    try:
        if 'parts' in msg['payload']:
            # Multipart message
            for part in msg['payload']['parts']:
                if part['mimeType'] == 'text/plain':
                    if 'data' in part['body']:
                        return base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                elif part['mimeType'] == 'text/html':
                    if 'data' in part['body']:
                        html_content = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                        # Remove HTML tags for URL extraction
                        return html.unescape(re.sub('<[^<]+?>', ' ', html_content))
                elif 'parts' in part:
                    # Nested parts
                    for subpart in part['parts']:
                        if subpart['mimeType'] == 'text/plain' and 'data' in subpart['body']:
                            return base64.urlsafe_b64decode(subpart['body']['data']).decode('utf-8')
        else:
            # Simple message
            if 'data' in msg['payload']['body']:
                body = base64.urlsafe_b64decode(msg['payload']['body']['data']).decode('utf-8')
                # Check if it's HTML
                if msg['payload']['mimeType'] == 'text/html':
                    return html.unescape(re.sub('<[^<]+?>', ' ', body))
                return body
    except Exception as e:
        print(f"Error extracting body: {e}")

    return ""

def search_emails():
    """Search for emails and extract data"""
    try:
        service = get_gmail_service()

        # Calculate date 30 days ago
        thirty_days_ago = datetime.now() - timedelta(days=30)
        date_str = thirty_days_ago.strftime('%Y/%m/%d')

        # Search query - body contains "רמי הי" and after 30 days ago
        query = f'"רמי הי" after:{date_str}'

        print(f"Searching for emails with query: {query}")

        # Search emails
        results = service.users().messages().list(userId='me', q=query).execute()
        messages = results.get('messages', [])

        if not messages:
            print("No emails found matching the criteria.")
            return []

        print(f"Found {len(messages)} emails matching the criteria")

        # Extract data from each email
        email_data = []

        for idx, message in enumerate(messages, 1):
            try:
                msg = service.users().messages().get(userId='me', id=message['id'], format='full').execute()

                # Extract headers
                headers = msg['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
                date_str = next((h['value'] for h in headers if h['name'] == 'Date'), '')

                # Parse and format date
                try:
                    # Parse the email date
                    from email.utils import parsedate_to_datetime
                    date_obj = parsedate_to_datetime(date_str)
                    formatted_date = date_obj.strftime('%Y-%m-%d %H:%M')
                except:
                    formatted_date = date_str

                # Extract email body
                body = get_email_body(msg)

                # Extract first URL
                first_url = extract_first_url(body)

                email_data.append({
                    'subject': subject,
                    'date': formatted_date,
                    'url': first_url
                })

                print(f"Processed email {idx}/{len(messages)}: {subject[:50]}...")

            except HttpError as error:
                print(f"Error processing message {message['id']}: {error}")
                continue

        return email_data

    except HttpError as error:
        print(f"An error occurred: {error}")
        return []

def create_excel_file(email_data):
    """Create Excel file with email data"""
    wb = Workbook()
    ws = wb.active
    ws.title = "Emails"

    # Set column headers (in Hebrew)
    headers = ['נושא', 'תאריך', 'קישור']
    ws.append(headers)

    # Make headers bold
    for cell in ws[1]:
        cell.font = Font(bold=True)

    # Add data rows
    for email in email_data:
        ws.append([email['subject'], email['date'], email['url']])

    # Adjust column widths
    ws.column_dimensions['A'].width = 50
    ws.column_dimensions['B'].width = 20
    ws.column_dimensions['C'].width = 60

    # Enable auto-filter
    ws.auto_filter.ref = ws.dimensions

    # Save workbook
    wb.save(OUTPUT_FILE)
    print(f"\nExcel file created successfully: {OUTPUT_FILE}")
    print(f"Total rows: {len(email_data)}")

def main():
    """Main function"""
    print("=" * 60)
    print("Gmail Email Search and Excel Export")
    print("=" * 60)
    print(f"Search criteria: Email body contains 'רמי הי'")
    print(f"Date range: Last 30 days")
    print(f"Output file: {OUTPUT_FILE}")
    print("=" * 60)
    print()

    # Search emails
    email_data = search_emails()

    if email_data:
        # Create Excel file
        create_excel_file(email_data)

        # Print summary
        print("\n" + "=" * 60)
        print("SUMMARY")
        print("=" * 60)
        print(f"Emails found: {len(email_data)}")
        print(f"Output file: {OUTPUT_FILE}")
        print("\nSample data (first 3 rows):")
        for i, email in enumerate(email_data[:3], 1):
            print(f"\n{i}. Subject: {email['subject']}")
            print(f"   Date: {email['date']}")
            print(f"   URL: {email['url']}")
    else:
        print("\nNo emails found. Creating empty Excel file with headers only.")
        create_excel_file([])

if __name__ == '__main__':
    main()
