#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gmail Authentication Helper
Completes OAuth2 authentication with provided redirect URL
"""

import os
import sys
from urllib.parse import urlparse, parse_qs
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow

# Gmail API Scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

# Paths
CREDENTIALS_PATH = '/mnt/c/courseAI/lesson19/private/client_secret_519209961509-r25vl835ieomr4d0lm5o1nvbke2ka7p4.apps.googleusercontent.com.json'
TOKEN_PATH = '/mnt/c/courseAI/lesson19/private/token.json'

def authenticate_with_url(redirect_url):
    """Complete authentication using redirect URL"""
    try:
        # Parse the redirect URL
        parsed = urlparse(redirect_url)
        params = parse_qs(parsed.query)

        if 'code' not in params:
            print("Error: No authorization code found in URL")
            return False

        auth_code = params['code'][0]
        print(f"Extracted authorization code: {auth_code[:20]}...")

        # Create flow
        flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
        flow.redirect_uri = 'http://localhost'

        # Exchange code for credentials
        print("Exchanging code for credentials...")
        flow.fetch_token(code=auth_code)
        creds = flow.credentials

        # Save credentials
        with open(TOKEN_PATH, 'w') as token:
            token.write(creds.to_json())

        print(f"✓ Authentication successful!")
        print(f"✓ Credentials saved to: {TOKEN_PATH}")
        return True

    except Exception as e:
        print(f"Error during authentication: {e}")
        return False

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python gmail_auth.py <redirect_url>")
        sys.exit(1)

    redirect_url = sys.argv[1]
    success = authenticate_with_url(redirect_url)

    if success:
        print("\nYou can now run gmail_search.py to search emails!")
        sys.exit(0)
    else:
        sys.exit(1)
