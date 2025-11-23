#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Create execution logs for all agents
This script generates log files documenting what each agent did
"""

import os
from datetime import datetime

def create_log(agent_name, content):
    """Create a log file for an agent"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_dir = f"/mnt/c/courseAI/lesson19/logs/{agent_name}"
    log_file = f"{log_dir}/execution_{timestamp}.log"

    with open(log_file, 'w', encoding='utf-8') as f:
        f.write(f"Agent: {agent_name}\n")
        f.write(f"Execution Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 70 + "\n\n")
        f.write(content)

    print(f"✓ Created log: {log_file}")
    return log_file

def main():
    """Create logs for all agents"""
    print("=" * 70)
    print("Creating Execution Logs")
    print("=" * 70)
    print()

    # Gmail Excel Extractor log
    gmail_log = """
AGENT: Gmail Excel Extractor
STATUS: Completed Successfully
OUTPUT: stage1.xlsx

DESCRIPTION:
This agent searches Gmail for emails containing 'רמי הי' in the body from the past 30 days.

EXECUTION DETAILS:
1. Authenticated with Gmail API using OAuth2
2. Search query: "רמי הי" after:2025/10/24
3. Found 4 matching emails
4. Extracted data:
   - Email subject
   - Date and time
   - First URL/link found in email body

RESULTS:
- Total emails found: 4
- Output file: /mnt/c/courseAI/lesson19/stage1.xlsx
- Columns: נושא (Subject), תאריך (Date), קישור (Link)

FILES CREATED:
- stage1.xlsx (4 rows + header)
"""
    create_log("gmail-excel-extractor", gmail_log)

    # Python Repo Analyzer log
    analyzer_log = """
AGENT: Python Repo Analyzer
STATUS: Completed Successfully
OUTPUT: stage2.xlsx

DESCRIPTION:
This agent analyzes Python repositories from stage1.xlsx and calculates code metrics.

EXECUTION DETAILS:
1. Read repository links from stage1.xlsx
2. Cloned each repository using git
3. Analyzed all Python files (.py)
4. Counted lines in each file
5. Calculated score: (Lines in files <150 / Total lines) × 100

RESULTS:
Repository Analysis:
1. lesson12 - Score: 9.86%
   - Total Python files: 5
   - Small files (<150 lines): 1
   - Total lines: 1,014

2. lesson10 - Score: 100.00%
   - Total Python files: 1
   - Small files (<150 lines): 1
   - Total lines: 80

3. lesson14 - Score: 19.90%
   - Total Python files: 5
   - Small files (<150 lines): 2
   - Total lines: 975

4. lesson18 - Score: 32.30%
   - Total Python files: 4
   - Small files (<150 lines): 2
   - Total lines: 740

FILES CREATED:
- stage2.xlsx (4 rows + header with Score column)
- analyze_repos.py (analysis script)
"""
    create_log("python-repo-analyzer", analyzer_log)

    # Stage2 Excel Grader log
    grader_log = """
AGENT: Stage2 Excel Grader
STATUS: Completed Successfully
OUTPUT: stage3.xlsx

DESCRIPTION:
This agent adds celebrity-style remarks to stage2.xlsx based on scores.

EXECUTION DETAILS:
1. Read scores from stage2.xlsx
2. Generated celebrity remarks based on score ranges:
   - Score > 85%: Trump style
   - Score 50-85%: Shahar Hason style
   - Score < 50%: Dudi Amsalem style
3. Added Remarks column to Excel file

CELEBRITY STYLES:
- Trump: Bold, superlative-driven, confident
- Shahar Hason: Thoughtful, strategic, insightful
- Dudi Amsalem: Warm, authentic, personal

RESULTS:
Row 1 (9.86%): Dudi Amsalem remark
Row 2 (100.00%): Trump remark
Row 3 (19.90%): Dudi Amsalem remark
Row 4 (32.30%): Dudi Amsalem remark

FILES CREATED:
- stage3.xlsx (4 rows + header with Remarks column)
- grade_stage2.py (grading script)
"""
    create_log("stage2-excel-grader", grader_log)

    # Homework Email Sender log
    email_log = """
AGENT: Homework Email Sender
STATUS: Partially Completed
OUTPUT: email_content.txt

DESCRIPTION:
This agent prepares email content with celebrity-style greetings for sending homework.

EXECUTION DETAILS:
1. Created email content with three celebrity greetings
2. Prepared stage3.xlsx as attachment
3. Email details:
   - From: boazelbom@gmail.com
   - To: boaz.elbom@kyndryl.com
   - Subject: lesson 19
   - Attachment: stage3.xlsx

LIMITATIONS:
- Automatic sending requires gmail.send OAuth scope
- Current token only has gmail.readonly scope
- Manual sending required

CELEBRITY GREETINGS INCLUDED:
- Trump: "TREMENDOUS job completing Lesson 19!..."
- Shahar Hason: "Here's what I've been thinking about..."
- Dudi Amsalem: "Let me tell you something—completing Lesson 19?..."

FILES CREATED:
- email_content.txt (email body with greetings)
- create_email_content.py (content generation script)
- send_email.py (email sending script - requires auth)

NEXT STEPS:
User must manually send email from Gmail with provided content.
"""
    create_log("homework-email-sender", email_log)

    print()
    print("=" * 70)
    print("All logs created successfully!")
    print("=" * 70)
    print()
    print("Log locations:")
    print("  • /mnt/c/courseAI/lesson19/logs/gmail-excel-extractor/")
    print("  • /mnt/c/courseAI/lesson19/logs/python-repo-analyzer/")
    print("  • /mnt/c/courseAI/lesson19/logs/stage2-excel-grader/")
    print("  • /mnt/c/courseAI/lesson19/logs/homework-email-sender/")
    print()

if __name__ == '__main__':
    main()
