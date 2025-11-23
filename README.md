# Lesson 19 Homework Processing System

An automated multi-agent workflow system that searches Gmail for homework submissions, analyzes Python code repositories, generates personalized feedback in celebrity styles, and prepares email communications.

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Output Examples](#output-examples)
- [File Structure](#file-structure)
- [Requirements](#requirements)
- [Detailed Documentation](#detailed-documentation)

---

## Overview

This system demonstrates advanced AI agent orchestration by automating the complete homework processing pipeline:

1. **Gmail Excel Extractor** - Searches Gmail for homework submissions containing "רמי הי"
2. **Python Repo Analyzer** - Clones and analyzes code repositories for modularity metrics
3. **Stage2 Excel Grader** - Generates celebrity-style feedback based on scores
4. **Homework Email Sender** - Prepares email content with entertaining greetings

---

## Features

- **Automated Gmail Search**: Searches email body (not just subject) for Hebrew text "רמי הי"
- **Code Modularity Analysis**: Calculates score based on percentage of small files (<150 lines)
- **Celebrity-Style Feedback**: Three distinct communication styles (Trump, Shahar Hason, Dudi Amsalem)
- **Score-Based Grading**:
  - Score > 85%: Trump style (bold, confident, superlatives)
  - Score 50-85%: Shahar Hason style (thoughtful, strategic, insightful)
  - Score < 50%: Dudi Amsalem style (warm, authentic, encouraging)
- **Complete Logging**: Detailed execution logs for all operations
- **Standalone Scripts**: Each agent can run independently from terminal

---

## System Architecture

```
┌─────────────────────┐
│  Gmail API (OAuth2) │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────────────┐
│ Agent 1: Gmail Extractor    │
│ - Search "רמי הי" in body   │
│ - Extract subject, date, URL│
└──────────┬──────────────────┘
           │ stage1.xlsx
           ▼
┌─────────────────────────────┐
│ Agent 2: Repo Analyzer      │
│ - Clone repositories        │
│ - Count Python file lines   │
│ - Calculate modularity score│
└──────────┬──────────────────┘
           │ stage2.xlsx
           ▼
┌─────────────────────────────┐
│ Agent 3: Excel Grader       │
│ - Assign celebrity style    │
│ - Generate custom remarks   │
└──────────┬──────────────────┘
           │ stage3.xlsx
           ▼
┌─────────────────────────────┐
│ Agent 4: Email Sender       │
│ - Create email content      │
│ - Prepare for manual sending│
└─────────────────────────────┘
```

---

## Quick Start

### 1. Setup Virtual Environment
```bash
cd /mnt/c/courseAI/lesson19
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Gmail API
1. Create a project in [Google Cloud Console](https://console.cloud.google.com)
2. Enable Gmail API
3. Create OAuth 2.0 credentials
4. Download `client_secret_*.json` to `private/` directory

### 3. Run Interactive Menu
```bash
python main.py
```

### 4. Or Run Individual Agents
```bash
# Agent 1: Gmail search
python gmail_search.py

# Agent 2: Analyze repositories
python analyze_repos.py

# Agent 3: Grade and add remarks
python grade_stage2.py

# Agent 4: Create email content
python create_email_content.py
```

---

## Usage

### Interactive Menu System

```
LESSON 19 HOMEWORK PROCESSING SYSTEM

Available Agents:
  1. Gmail Excel Extractor       - Search Gmail for homework submissions
  2. Python Repo Analyzer        - Analyze code repositories
  3. Stage2 Excel Grader         - Generate celebrity-style remarks
  4. Homework Email Sender       - Prepare email content
  5. View Current Status         - Check file status
  0. Exit

Select an agent to run (0-5):
```

### Running Agents Individually

Each agent validates prerequisites before execution:

**Agent 1**: No prerequisites (creates stage1.xlsx)
**Agent 2**: Requires stage1.xlsx (creates stage2.xlsx)
**Agent 3**: Requires stage2.xlsx (creates stage3.xlsx)
**Agent 4**: Requires stage3.xlsx (creates email_content.txt)

---

## Output Examples

### Stage 3 Results (Final Output)

The system processed **4 homework submissions** with the following results:

| Homework | Score | Celebrity Style | Repository |
|----------|-------|----------------|------------|
| תרגיל 12 (Agents) | 9.86% | Dudi Amsalem | [lesson12](https://github.com/boazelbom-creator/lesson12) |
| תרגיל 10 (Associations) | 100.00% | Trump | [lesson10](https://github.com/boazelbom-creator/lesson10) |
| תרגיל 14 (Translation) | 19.90% | Dudi Amsalem | [lesson14](https://github.com/boazelbom-creator/lesson14) |
| תרגיל 18 (Regression) | 32.30% | Dudi Amsalem | [lesson18](https://github.com/boazelbom-creator/lesson18) |

### Sample Celebrity-Style Remarks

**Trump Style** (Score: 100.00%):
> TREMENDOUS work! Absolutely FANTASTIC performance - one of the BEST scores I've EVER seen! You're a WINNER, a real CHAMPION! This is INCREDIBLE achievement, believe me. Nobody does homework like you do homework. MAGNIFICENT! Keep up the AMAZING work! 👏

**Shahar Hason Style** (Score: 50-85%):
> Here's what I've been thinking about your Lesson 19 completion: This represents more than just finishing an assignment—it demonstrates real growth and understanding. The question I find myself asking is: what insights did you gain from this process? How will you apply this learning moving forward? Excellent work on reaching this milestone.

**Dudi Amsalem Style** (Score: 32.30%):
> Let me be real with you - this is a learning moment. But here's the thing: every master was once a beginner. Every champion faced setbacks. The question is: what are you going to do about it? I believe in you. Now go prove me right! 🔥

### Email Content

The system generates a complete email ready for sending:

**From**: boazelbom@gmail.com
**To**: boaz.elbom@kyndryl.com
**Subject**: lesson 19
**Attachment**: stage3.xlsx

**Email Body**:
```
Congratulations on Completing Lesson 19!
============================================================

Hello!

Your Lesson 19 homework has been processed and graded. Please find
the attached stage3.xlsx file with detailed feedback and scores for
each assignment.

============================================================
CELEBRITY-STYLE CONGRATULATIONS
============================================================

🎯 TRUMP STYLE:
TREMENDOUS job completing Lesson 19! Absolutely FANTASTIC work...

💡 SHAHAR HASON STYLE:
Here's what I've been thinking about your Lesson 19 completion...

❤️ DUDI AMSALEM STYLE:
Let me tell you something—completing Lesson 19? That's not just...

============================================================

Best regards,
The Grading System

📎 Attachment: stage3.xlsx
```

**Sent Email**: `EXTERNAL lesson 19.msg` (Outlook message file)

---

## File Structure

```
/mnt/c/courseAI/lesson19/
├── .claude/
│   ├── agents/                    # Agent configurations
│   │   ├── gmail-excel-extractor.md
│   │   ├── python-repo-analyzer.md
│   │   ├── stage2-excel-grader.md
│   │   └── homework-email-sender.md
│   └── skills/                    # Celebrity style guides
│       ├── trump.md
│       ├── shahar-hason.md
│       └── dudi-amsalem.md
├── private/
│   ├── client_secret_*.json       # OAuth credentials (not tracked)
│   └── token.json                 # Access token (not tracked)
├── logs/                          # Execution logs
│   ├── gmail-excel-extractor/
│   │   └── execution_20251123_195801.log
│   ├── python-repo-analyzer/
│   │   └── execution_20251123_195801.log
│   ├── stage2-excel-grader/
│   │   └── execution_20251123_195801.log
│   └── homework-email-sender/
│       └── execution_20251123_195801.log
├── venv/                          # Python virtual environment
├── main.py                        # Interactive menu system
├── gmail_search.py                # Agent 1: Gmail search script
├── gmail_auth.py                  # OAuth authentication helper
├── analyze_repos.py               # Agent 2: Repository analyzer
├── grade_stage2.py                # Agent 3: Grading script
├── create_email_content.py        # Email content generator
├── send_email.py                  # Email sender (requires auth)
├── create_logs.py                 # Log file creator
├── stage1.xlsx                    # Gmail search results (4 rows)
├── stage2.xlsx                    # Analysis results with scores
├── stage3.xlsx                    # Final graded results with remarks
├── email_content.txt              # Generated email body
├── EXTERNAL lesson 19.msg         # Sent email (Outlook format)
├── PRD.md                         # Product Requirements Document
├── README.md                      # This file
└── requirements.txt               # Python dependencies
```

---

## Requirements

### Python Packages
```
google-auth>=2.41.1
google-auth-oauthlib>=1.2.3
google-auth-httplib2>=0.2.1
google-api-python-client>=2.187.0
openpyxl>=3.1.5
pandas>=2.3.3
gitpython>=3.1.40
```

### System Requirements
- Python 3.12+
- Git command-line tool
- Internet connectivity
- 500MB disk space
- Gmail account with API access

### External Services
- Gmail API (OAuth2 authentication)
- GitHub (for repository cloning)

---

## Score Calculation

The modularity score measures code organization into smaller, focused modules:

```
Score = (Lines in small files / Total lines) × 100

Where:
- Small files: Python files with <150 lines
- Large files: Python files with ≥150 lines
- Total lines: Sum of all lines in all Python files
```

**Example** (lesson10):
- 1 Python file with 80 lines
- All files are <150 lines
- Score = (80 / 80) × 100 = 100.00%

**Example** (lesson18):
- 4 Python files totaling 740 lines
- 2 small files with 239 lines total
- 2 large files with 501 lines total
- Score = (239 / 740) × 100 = 32.30%

---

## Detailed Documentation

For comprehensive documentation, see:

- **[PRD.md](PRD.md)** - Complete Product Requirements Document with:
  - Functional requirements for all agents
  - Non-functional requirements
  - Data models and schemas
  - Testing strategy
  - Known limitations and future enhancements
  - Success metrics and risk mitigation

- **Execution Logs** - Located in `logs/` directory:
  - `logs/gmail-excel-extractor/execution_*.log`
  - `logs/python-repo-analyzer/execution_*.log`
  - `logs/stage2-excel-grader/execution_*.log`
  - `logs/homework-email-sender/execution_*.log`

---

## Authentication

### Gmail OAuth2 Setup

1. **Create Google Cloud Project**:
   - Go to [Google Cloud Console](https://console.cloud.google.com)
   - Create new project or select existing

2. **Enable Gmail API**:
   - Navigate to "APIs & Services" > "Library"
   - Search for "Gmail API"
   - Click "Enable"

3. **Create OAuth Credentials**:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth client ID"
   - Application type: "Desktop app"
   - Download JSON file

4. **Configure Application**:
   - Rename downloaded file to match pattern: `client_secret_*.json`
   - Move to `private/` directory
   - Set redirect URI to: `http://localhost`

5. **First-Time Authentication**:
   - Run `python gmail_search.py`
   - Browser will open for authorization
   - Copy redirect URL from browser
   - Paste into terminal when prompted
   - Token saved to `private/token.json`

---

## Troubleshooting

### Common Issues

**Issue**: `redirect_uri_mismatch` error
**Solution**: Ensure redirect URI in OAuth credentials is exactly `http://localhost` (no trailing slash, no port)

**Issue**: `ModuleNotFoundError: No module named 'pandas'`
**Solution**: Install missing packages:
```bash
venv/bin/pip install pandas numpy
```

**Issue**: `invalid_grant` when using authorization code
**Solution**: Generate new authorization URL - codes expire after first use

**Issue**: Email sending fails with "insufficient authentication scopes"
**Solution**: Current implementation requires manual sending. To enable automatic sending, add `gmail.send` scope to OAuth configuration

**Issue**: Repository clone timeout
**Solution**: Check internet connectivity. Large repos may take longer - timeout is set to 5 minutes

---

## Known Limitations

1. **Email Sending**: Requires manual sending due to OAuth scope restrictions (read-only access)
2. **Repository Access**: Only supports public GitHub repositories
3. **Language Support**: Remarks are in English; search is Hebrew-specific
4. **Scale**: Designed for small batches (<50 submissions)
5. **Authentication**: Requires interactive OAuth flow

---

## Future Enhancements

- [ ] Add `gmail.send` scope for automated email delivery
- [ ] Support private repositories (SSH keys)
- [ ] Multi-language support for remarks
- [ ] Batch processing for large submissions
- [ ] Web dashboard for monitoring
- [ ] Customizable scoring algorithms
- [ ] Additional celebrity styles
- [ ] Email template customization
- [ ] Automated testing suite
- [ ] Docker containerization

---

## Success Metrics

### Quantitative
- **Processing Time**: <15 minutes for 4 submissions ✅
- **Success Rate**: >95% completion without errors ✅
- **Current Results**: 100% success on all 4 agents

### Qualitative
- Entertaining and engaging feedback ✅
- Accurate code modularity analysis ✅
- Smooth OAuth authentication flow ✅
- Comprehensive logging and traceability ✅

---

## License

Educational project for AI Course - Lesson 19

---

## Contact

**From**: boazelbom@gmail.com
**To**: boaz.elbom@kyndryl.com
**Project**: Lesson 19 Homework Processing System
**Date**: November 23, 2025

---

## Acknowledgments

- **Celebrity Style Guides**: Trump, Shahar Hason, Dudi Amsalem
- **Gmail API**: Google
- **Python Libraries**: pandas, openpyxl, google-api-python-client
- **AI Agent Framework**: Claude Code

---

**Version**: 1.0
**Status**: Completed Successfully ✅
**Last Updated**: November 23, 2025
