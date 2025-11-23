#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail Email Sender with Attachment
Sends an email with celebrity-style greetings and file attachment
"""

import os
import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Gmail API Scopes - need send permission
SCOPES = ['https://www.googleapis.com/auth/gmail.send']

# Paths
CREDENTIALS_PATH = '/mnt/c/courseAI/lesson19/private/client_secret_519209961509-r25vl835ieomr4d0lm5o1nvbke2ka7p4.apps.googleusercontent.com.json'
TOKEN_PATH = '/mnt/c/courseAI/lesson19/private/token_send.json'

def get_gmail_service():
    """Authenticate and return Gmail API service"""
    creds = None

    # Check if token.json exists
    if os.path.exists(TOKEN_PATH):
        try:
            creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)
        except Exception as e:
            print(f"Error loading credentials: {e}")
            creds = None

    # If credentials are invalid or don't exist, authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                print("Refreshing expired credentials...")
                creds.refresh(Request())
            except Exception as e:
                print(f"Error refreshing credentials: {e}")
                print("Need to re-authenticate...")
                creds = None

        if not creds:
            import sys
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
            print("Copy the ENTIRE URL from your browser's address bar.")
            print("="*70 + "\n")

            # Check if running interactively
            if sys.stdin.isatty():
                code = input('Paste the full redirect URL here: ').strip()
            else:
                print("ERROR: This script requires interactive authentication.")
                print("Please run it directly from the command line:")
                print(f"python {__file__}")
                return None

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

def create_message_with_attachment(sender, to, subject, message_text, file_path):
    """Create a message with an attachment"""
    message = MIMEMultipart()
    message['to'] = to
    message['from'] = sender
    message['subject'] = subject

    # Add message body
    msg = MIMEText(message_text, 'plain', 'utf-8')
    message.attach(msg)

    # Add attachment
    if os.path.exists(file_path):
        content_type = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        main_type, sub_type = content_type.split('/', 1)

        with open(file_path, 'rb') as fp:
            msg = MIMEBase(main_type, sub_type)
            msg.set_payload(fp.read())
            encoders.encode_base64(msg)

        filename = os.path.basename(file_path)
        msg.add_header('Content-Disposition', 'attachment', filename=filename)
        message.attach(msg)
    else:
        print(f"Warning: File not found: {file_path}")

    # Encode message
    raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')
    return {'raw': raw_message}

def send_message(service, user_id, message):
    """Send an email message"""
    try:
        message = service.users().messages().send(userId=user_id, body=message).execute()
        print(f"Message sent successfully! Message Id: {message['id']}")
        return message
    except HttpError as error:
        print(f"An error occurred: {error}")
        return None

def main():
    """Main function to send email"""
    # Email configuration
    sender = "boazelbom@gmail.com"
    to = "boaz.elbom@kyndryl.com"
    subject = "lesson 19"
    attachment_path = "/mnt/c/courseAI/lesson19/stage3.xlsx"

    # Create celebrity-style greetings
    email_body = """**TRUMP STYLE GREETING:**

Tremendous work, absolutely TREMENDOUS! Let me tell you, I've seen a lot of homework in my time - nobody knows homework better than me, believe me - and this is some of the BEST work I've ever seen! You crushed it, totally crushed it! This is WINNING at the highest level!

**SHAHAR HASON STYLE GREETING:**

Yofi meod! Listen, completing this assignment shows real dedication and growth mindset. You've demonstrated exactly what we talked about - taking complex concepts and turning them into actionable results. This is the kind of work that moves the needle. Keep building on this momentum!

**DUDI AMSALEM STYLE GREETING:**

Achla! Let me tell you something - this homework? It's the real deal. You didn't just do the work, you owned it. That's what I'm talking about! You showed up, put in the effort, and delivered. Kol hakavod, my friend. This is how it's done!

---
Best regards,
Your AI Assistant
"""

    print("="*60)
    print("Gmail Email Sender")
    print("="*60)
    print(f"From: {sender}")
    print(f"To: {to}")
    print(f"Subject: {subject}")
    print(f"Attachment: {attachment_path}")
    print("="*60)
    print()

    # Get Gmail service
    service = get_gmail_service()
    if not service:
        print("Failed to authenticate with Gmail API")
        return

    # Create message
    message = create_message_with_attachment(sender, to, subject, email_body, attachment_path)

    # Send message
    result = send_message(service, 'me', message)

    if result:
        print("\n" + "="*60)
        print("EMAIL SENT SUCCESSFULLY!")
        print("="*60)
    else:
        print("\n" + "="*60)
        print("FAILED TO SEND EMAIL")
        print("="*60)

if __name__ == '__main__':
    main()
