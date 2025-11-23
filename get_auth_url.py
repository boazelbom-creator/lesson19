#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate Gmail Authentication URL
"""

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ['https://www.googleapis.com/auth/gmail.send']
CREDENTIALS_PATH = '/mnt/c/courseAI/lesson19/private/client_secret_519209961509-r25vl835ieomr4d0lm5o1nvbke2ka7p4.apps.googleusercontent.com.json'

flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
flow.redirect_uri = 'http://localhost'

auth_url, _ = flow.authorization_url(prompt='consent')
print("\nPlease visit this URL to authorize email sending:")
print("="*70)
print(auth_url)
print("="*70)
print("\nAfter authorizing, copy the full redirect URL from your browser.")
