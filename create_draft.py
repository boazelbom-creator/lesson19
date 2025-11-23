#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Create Draft Email in Gmail
Uses existing token with gmail.modify scope to create a draft
"""

import os
import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# Use existing token - we'll need gmail.compose or gmail.modify scope
TOKEN_PATH = '/mnt/c/courseAI/lesson19/private/token.json'

def get_gmail_service():
    """Get Gmail service using existing token"""
    if not os.path.exists(TOKEN_PATH):
        print("Error: Token not found. Please authenticate first.")
        return None

    try:
        creds = Credentials.from_authorized_user_file(TOKEN_PATH)

        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                print("Refreshing credentials...")
                creds.refresh(Request())
                with open(TOKEN_PATH, 'w') as token:
                    token.write(creds.to_json())

        return build('gmail', 'v1', credentials=creds)
    except Exception as e:
        print(f"Error getting Gmail service: {e}")
        return None

def create_message_with_attachment(sender, to, subject, message_text, file_path):
    """Create a message with an attachment"""
    message = MIMEMultipart()
    message['to'] = to
    message['from'] = sender
    message['subject'] = subject

    # Add body
    msg = MIMEText(message_text, 'plain', 'utf-8')
    message.attach(msg)

    # Add attachment
    if os.path.exists(file_path):
        with open(file_path, 'rb') as f:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(f.read())
            encoders.encode_base64(part)

            filename = os.path.basename(file_path)
            part.add_header('Content-Disposition', f'attachment; filename={filename}')
            message.attach(part)
    else:
        print(f"Warning: Attachment file not found: {file_path}")

    # Encode the message
    raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
    return {'raw': raw}

def create_draft(service, user_id, message_body):
    """Create a draft email"""
    try:
        draft = {'message': message_body}
        draft = service.users().drafts().create(userId=user_id, body=draft).execute()

        print(f"\n✓ Draft created successfully!")
        print(f"Draft ID: {draft['id']}")
        print(f"\nYou can find this draft in your Gmail Drafts folder.")
        print(f"Open Gmail and look for the draft with subject 'lesson 19'")

        return draft
    except HttpError as error:
        print(f'An error occurred: {error}')
        if 'insufficientPermissions' in str(error) or 'Request had insufficient authentication scopes' in str(error):
            print("\nThe current token doesn't have permission to create drafts.")
            print("This requires 'gmail.compose' or 'gmail.modify' scope.")
            print("\nAlternative: Copy the email content from email_content.txt and create the draft manually.")
        return None

def main():
    """Create the draft email"""
    print("="*70)
    print("Creating Draft Email in Gmail")
    print("="*70)

    # Email content from our generated file
    email_body = """Congratulations on Completing Lesson 19!
============================================================

Hello!

Your Lesson 19 homework has been processed and graded. Please find the attached stage3.xlsx file with detailed feedback and scores for each assignment.

============================================================
CELEBRITY-STYLE CONGRATULATIONS
============================================================

🎯 TRUMP STYLE:
---
TREMENDOUS job completing Lesson 19! Absolutely FANTASTIC work - one of the BEST homework submissions I've EVER seen! You're a WINNER, a real CHAMPION! This is INCREDIBLE achievement, believe me. Nobody does homework like you do homework. MAGNIFICENT! Keep up the AMAZING work! 👏

💡 SHAHAR HASON STYLE:
---
Here's what I've been thinking about your Lesson 19 completion: This represents more than just finishing an assignment—it demonstrates real growth and understanding. The question I find myself asking is: what insights did you gain from this process? How will you apply this learning moving forward? Excellent work on reaching this milestone.

❤️ DUDI AMSALEM STYLE:
---
Let me tell you something—completing Lesson 19? That's not just checking a box. I see the effort, the dedication, the late nights. You're not just doing the work, you're growing, learning, becoming better. That's what it's all about. Keep this momentum going, my friend. Proud of you! 🙌

============================================================

Best regards,
The Grading System

📎 Attachment: stage3.xlsx
"""

    service = get_gmail_service()
    if not service:
        return

    # Create message
    sender = "boazelbom@gmail.com"
    to = "boaz.elbom@kyndryl.com"
    subject = "lesson 19"
    attachment_path = "/mnt/c/courseAI/lesson19/stage3.xlsx"

    print(f"\nPreparing draft:")
    print(f"  From: {sender}")
    print(f"  To: {to}")
    print(f"  Subject: {subject}")
    print(f"  Attachment: {attachment_path}")
    print()

    message = create_message_with_attachment(sender, to, subject, email_body, attachment_path)

    # Create draft
    create_draft(service, 'me', message)

if __name__ == '__main__':
    main()
