# Product Requirements Document (PRD)
## Lesson 19 Homework Processing System

**Version:** 1.0
**Date:** November 23, 2025
**Author:** AI Course - Lesson 19
**Status:** Completed

---

## 1. Executive Summary

The Lesson 19 Homework Processing System is an automated multi-agent workflow that searches Gmail for homework submissions, analyzes Python code repositories, generates personalized feedback in celebrity styles, and prepares email communications. The system demonstrates advanced AI agent orchestration and automation capabilities.

---

## 2. Product Overview

### 2.1 Purpose
Automate the complete homework processing pipeline from email extraction to graded feedback generation, reducing manual effort and providing consistent, entertaining feedback.

### 2.2 Target Users
- Course instructors managing Python programming assignments
- Students receiving automated feedback
- Educational administrators tracking submission metrics

### 2.3 Key Benefits
- **Automation**: End-to-end processing with minimal manual intervention
- **Consistency**: Standardized grading and feedback generation
- **Entertainment**: Celebrity-style remarks make feedback engaging
- **Scalability**: Can process multiple submissions efficiently
- **Traceability**: Complete logging of all operations

---

## 3. System Architecture

### 3.1 Components

#### Agent 1: Gmail Excel Extractor
**Purpose:** Search Gmail and extract homework submission data
**Input:** Gmail account credentials
**Output:** stage1.xlsx (subjects, dates, repository links)

#### Agent 2: Python Repo Analyzer
**Purpose:** Clone and analyze Python repositories
**Input:** stage1.xlsx (repository links)
**Output:** stage2.xlsx (original data + code metrics scores)

#### Agent 3: Stage2 Excel Grader
**Purpose:** Generate celebrity-style feedback remarks
**Input:** stage2.xlsx (with scores)
**Output:** stage3.xlsx (with personalized remarks)

#### Agent 4: Homework Email Sender
**Purpose:** Prepare email content for sending results
**Input:** stage3.xlsx
**Output:** email_content.txt (formatted email with greetings)

### 3.2 Technology Stack
- **Language:** Python 3.12
- **APIs:** Gmail API (OAuth2)
- **Libraries:**
  - google-auth, google-api-python-client (Gmail integration)
  - pandas (data processing)
  - openpyxl (Excel file handling)
  - gitpython (repository cloning)
- **Environment:** Virtual environment (venv)

---

## 4. Functional Requirements

### 4.1 Gmail Excel Extractor

#### FR-1.1: Email Search
- **Description:** Search Gmail for emails containing "רמי הי" (Hebrew text)
- **Search Scope:** Email body (not just subject)
- **Time Range:** Last 30 days from execution date
- **Authentication:** OAuth2 with read-only scope

#### FR-1.2: Data Extraction
- **Fields:**
  - Subject (full text)
  - Date (formatted as YYYY-MM-DD HH:MM)
  - First URL found in email body
- **Output Format:** Excel file with Hebrew headers

#### FR-1.3: Error Handling
- Handle emails without links (display "אין קישור")
- Support both HTML and plain text emails
- Handle Hebrew text encoding (UTF-8)

### 4.2 Python Repo Analyzer

#### FR-2.1: Repository Cloning
- Clone repositories using git (depth=1 for efficiency)
- Support GitHub repositories
- Timeout after 5 minutes per repository

#### FR-2.2: Code Analysis
- Find all Python files (.py) recursively
- Count lines in each file (including empty lines)
- Categorize files as "small" (<150 lines) or "large" (≥150 lines)

#### FR-2.3: Score Calculation
**Formula:** `Score = (Lines in small files / Total lines) × 100`

**Rationale:** Measures code modularity - higher percentage indicates better code organization into smaller, focused modules.

#### FR-2.4: Output
- Add "Score" column to stage2.xlsx
- Preserve all original columns from stage1.xlsx
- Round scores to 2 decimal places

### 4.3 Stage2 Excel Grader

#### FR-3.1: Celebrity Assignment
**Score-based assignment:**
- Score > 85%: Trump style
- Score 50-85%: Shahar Hason style
- Score < 50%: Dudi Amsalem style

#### FR-3.2: Remark Styles

**Trump Style:**
- Bold, confident language
- Superlatives (TREMENDOUS, FANTASTIC, BEST)
- Exclamation points
- Personal pronouns
- Winner/loser dichotomy

**Shahar Hason Style:**
- Thoughtful, analytical
- Question-driven
- Strategic thinking
- Product management perspective
- Emphasis on learning and growth

**Dudi Amsalem Style:**
- Warm, personal tone
- Authentic, vulnerable
- Story-driven
- Encouraging and supportive
- Relational focus

#### FR-3.3: Remark Generation
- Generate context-appropriate remarks based on score ranges
- Include celebrity name in bracket prefix
- One remark per row
- Support for 4 score thresholds per celebrity

### 4.4 Homework Email Sender

#### FR-4.1: Email Content Generation
- Create email body with three celebrity-style greetings
- Include congratulatory message
- Format with clear sections and emojis
- Support UTF-8 encoding

#### FR-4.2: Email Configuration
- From: boazelbom@gmail.com
- To: boaz.elbom@kyndryl.com
- Subject: "lesson 19"
- Attachment: stage3.xlsx

#### FR-4.3: Delivery Options
- Save email content to text file
- Support manual sending (due to OAuth scope limitations)
- Future: Automated sending with gmail.send scope

---

## 5. Non-Functional Requirements

### 5.1 Performance
- **Gmail Search:** Complete within 30 seconds for 100 emails
- **Repository Analysis:** Process each repo within 5 minutes
- **Excel Generation:** Complete within 10 seconds per file
- **Total Pipeline:** Complete all 4 stages within 15 minutes

### 5.2 Reliability
- Graceful error handling for network failures
- Retry logic for transient errors
- Data validation at each stage
- Comprehensive logging

### 5.3 Security
- OAuth2 authentication (no password storage)
- Read-only Gmail access by default
- Token encryption and secure storage
- No sensitive data in logs

### 5.4 Usability
- Interactive menu system
- Clear progress indicators
- Informative error messages
- File existence validation before operations

### 5.5 Maintainability
- Modular agent design
- Self-contained scripts
- Comprehensive logging
- Clear documentation

---

## 6. User Interface

### 6.1 Main Menu
```
LESSON 19 HOMEWORK PROCESSING SYSTEM

Available Agents:
  1. Gmail Excel Extractor
  2. Python Repo Analyzer
  3. Stage2 Excel Grader
  4. Homework Email Sender
  5. View Current Status
  0. Exit
```

### 6.2 Agent Execution Flow
1. Display agent description
2. Check prerequisites
3. Confirm execution
4. Show progress
5. Display results
6. Return to menu

---

## 7. Data Models

### 7.1 stage1.xlsx
| Column | Type | Description |
|--------|------|-------------|
| נושא (Subject) | String | Email subject line |
| תאריך (Date) | DateTime | Email date (YYYY-MM-DD HH:MM) |
| קישור (Link) | URL | First URL from email body |

### 7.2 stage2.xlsx
| Column | Type | Description |
|--------|------|-------------|
| נושא (Subject) | String | Email subject line |
| תאריך (Date) | DateTime | Email date |
| קישור (Link) | URL | Repository URL |
| Score | Float | Code modularity score (0-100) |

### 7.3 stage3.xlsx
| Column | Type | Description |
|--------|------|-------------|
| נושא (Subject) | String | Email subject line |
| תאריך (Date) | DateTime | Email date |
| קישור (Link) | URL | Repository URL |
| Score | Float | Code modularity score |
| Remarks | String | Celebrity-style feedback |

---

## 8. File Structure

```
/mnt/c/courseAI/lesson19/
├── .claude/
│   ├── agents/               # Agent configurations
│   └── skills/               # Celebrity style guides
│       ├── trump.md
│       ├── shahar-hason.md
│       └── dudi-amsalem.md
├── private/
│   ├── client_secret_*.json  # OAuth credentials
│   └── token.json            # Access token
├── logs/                     # Execution logs
│   ├── gmail-excel-extractor/
│   ├── python-repo-analyzer/
│   ├── stage2-excel-grader/
│   └── homework-email-sender/
├── venv/                     # Python virtual environment
├── main.py                   # Interactive menu system
├── gmail_search.py           # Agent 1 script
├── analyze_repos.py          # Agent 2 script
├── grade_stage2.py           # Agent 3 script
├── create_email_content.py   # Agent 4 helper
├── stage1.xlsx               # Search results
├── stage2.xlsx               # Analysis results
├── stage3.xlsx               # Graded results
├── email_content.txt         # Email content
└── PRD.md                    # This document
```

---

## 9. Dependencies

### 9.1 Python Packages
```
google-auth>=2.41.1
google-auth-oauthlib>=1.2.3
google-auth-httplib2>=0.2.1
google-api-python-client>=2.187.0
openpyxl>=3.1.5
pandas>=2.3.3
```

### 9.2 External Services
- Gmail API (requires Google Cloud Console project)
- GitHub (for repository access)

### 9.3 System Requirements
- Python 3.12+
- Git command-line tool
- Internet connectivity
- 500MB disk space

---

## 10. Testing Strategy

### 10.1 Unit Tests
- Test each celebrity remark generator
- Validate score calculation logic
- Test URL extraction from emails
- Verify Excel file operations

### 10.2 Integration Tests
- Test complete pipeline execution
- Verify data flow between agents
- Test error recovery scenarios
- Validate OAuth authentication flow

### 10.3 User Acceptance Tests
- Execute full workflow with real data
- Verify output quality
- Test all menu options
- Validate log file generation

---

## 11. Known Limitations

### 11.1 Current Limitations
1. **Email Sending:** Requires manual sending due to OAuth scope restrictions
2. **Repository Access:** Only supports public GitHub repositories
3. **Language Support:** Remarks are in English; email search is Hebrew-specific
4. **Scale:** Designed for small batches (< 50 submissions)
5. **Authentication:** Requires interactive OAuth flow (no service account support)

### 11.2 Future Enhancements
1. Add gmail.send scope for automated email delivery
2. Support private repositories (SSH keys)
3. Multi-language support for remarks
4. Batch processing for large submissions
5. Web dashboard for monitoring
6. Customizable scoring algorithms
7. Additional celebrity styles
8. Email template customization

---

## 12. Success Metrics

### 12.1 Quantitative Metrics
- **Processing Time:** < 15 minutes for 4 submissions
- **Success Rate:** > 95% completion without errors
- **Code Coverage:** > 80% test coverage
- **User Satisfaction:** > 4.5/5 rating

### 12.2 Qualitative Metrics
- Feedback quality and entertainment value
- System reliability and stability
- Ease of use and setup
- Documentation clarity

---

## 13. Risks and Mitigations

| Risk | Impact | Probability | Mitigation |
|------|--------|-------------|------------|
| Gmail API quota exceeded | High | Low | Implement rate limiting |
| Repository clone timeout | Medium | Medium | Increase timeout, add retry logic |
| Invalid OAuth token | High | Low | Automatic token refresh |
| Malformed Excel files | Medium | Low | Input validation |
| Network connectivity | High | Low | Offline mode for analysis |

---

## 14. Deployment Plan

### 14.1 Prerequisites
1. Google Cloud Console project with Gmail API enabled
2. OAuth 2.0 credentials configured
3. Python 3.12+ installed
4. Git installed

### 14.2 Installation Steps
1. Clone/download project files
2. Create virtual environment: `python3 -m venv venv`
3. Install dependencies: `venv/bin/pip install -r requirements.txt`
4. Configure OAuth credentials in `private/` directory
5. Run initial authentication: `venv/bin/python gmail_search.py`
6. Launch main menu: `venv/bin/python main.py`

### 14.3 Configuration
- Update email addresses in scripts if needed
- Modify search criteria in gmail_search.py
- Adjust score thresholds in grade_stage2.py
- Customize celebrity remarks if desired

---

## 15. Support and Maintenance

### 15.1 Documentation
- README.md for quick start
- Inline code comments
- Execution logs for troubleshooting
- This PRD for comprehensive reference

### 15.2 Monitoring
- Check log files in logs/ directory
- Review stage files for data quality
- Monitor OAuth token expiration
- Track execution times

### 15.3 Updates
- Periodic dependency updates
- Security patches
- Feature enhancements based on feedback
- Bug fixes as reported

---

## 16. Appendix

### 16.1 Glossary
- **Agent:** Autonomous component performing specific task
- **OAuth2:** Authentication protocol for API access
- **Stage:** Intermediate data file in processing pipeline
- **Celebrity Style:** Distinctive communication pattern
- **Score:** Code modularity metric (0-100%)

### 16.2 References
- Gmail API Documentation: https://developers.google.com/gmail/api
- Python pandas Documentation: https://pandas.pydata.org/docs/
- OAuth 2.0 Specification: https://oauth.net/2/

### 16.3 Revision History
| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-11-23 | AI Course | Initial release |

---

**Document End**
