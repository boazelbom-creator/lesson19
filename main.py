#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Main Program - Lesson 19 Homework Processing System
Interactive menu to run each agent separately
"""

import os
import subprocess
import sys

def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print the program header"""
    print("=" * 70)
    print(" " * 15 + "LESSON 19 HOMEWORK PROCESSING SYSTEM")
    print("=" * 70)
    print()

def print_menu():
    """Print the main menu"""
    print("Available Agents:")
    print()
    print("  1. Gmail Excel Extractor")
    print("     └─ Search Gmail for emails and extract data to stage1.xlsx")
    print()
    print("  2. Python Repo Analyzer")
    print("     └─ Analyze Python repositories and calculate scores (stage2.xlsx)")
    print()
    print("  3. Stage2 Excel Grader")
    print("     └─ Add celebrity-style remarks based on scores (stage3.xlsx)")
    print()
    print("  4. Homework Email Sender")
    print("     └─ Send stage3 file via email with greetings")
    print()
    print("  5. View Current Status")
    print("     └─ Check which files exist and their details")
    print()
    print("  0. Exit")
    print()
    print("=" * 70)

def check_file_exists(filepath):
    """Check if a file exists and return its status"""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        return f"✓ EXISTS ({size} bytes)"
    else:
        return "✗ NOT FOUND"

def view_status():
    """Display current status of all files"""
    print("\n" + "=" * 70)
    print("CURRENT STATUS")
    print("=" * 70)
    print()

    files = {
        "stage1.xlsx": "/mnt/c/courseAI/lesson19/stage1.xlsx",
        "stage2.xlsx": "/mnt/c/courseAI/lesson19/stage2.xlsx",
        "stage3.xlsx": "/mnt/c/courseAI/lesson19/stage3.xlsx",
        "email_content.txt": "/mnt/c/courseAI/lesson19/email_content.txt",
        "token.json": "/mnt/c/courseAI/lesson19/private/token.json",
    }

    for name, path in files.items():
        status = check_file_exists(path)
        print(f"  {name:25} {status}")

    print()
    print("=" * 70)
    input("\nPress Enter to continue...")

def run_gmail_extractor():
    """Run the Gmail Excel Extractor agent"""
    print("\n" + "=" * 70)
    print("Running Gmail Excel Extractor Agent")
    print("=" * 70)
    print()
    print("This agent will:")
    print("  1. Search your Gmail for emails containing 'רמי הי'")
    print("  2. Extract subjects, dates, and links")
    print("  3. Create stage1.xlsx with the results")
    print()

    confirm = input("Continue? (y/n): ").strip().lower()
    if confirm != 'y':
        print("Cancelled.")
        return

    print("\nRunning agent...")
    script_path = "/mnt/c/courseAI/lesson19/gmail_search.py"
    venv_python = "/mnt/c/courseAI/lesson19/venv/bin/python"

    try:
        result = subprocess.run([venv_python, script_path], check=True)
        print("\n✓ Agent completed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Agent failed with error code {e.returncode}")
    except FileNotFoundError:
        print(f"\n✗ Error: Script not found at {script_path}")

    input("\nPress Enter to continue...")

def run_repo_analyzer():
    """Run the Python Repo Analyzer agent"""
    print("\n" + "=" * 70)
    print("Running Python Repo Analyzer Agent")
    print("=" * 70)
    print()

    # Check if stage1.xlsx exists
    if not os.path.exists("/mnt/c/courseAI/lesson19/stage1.xlsx"):
        print("✗ ERROR: stage1.xlsx not found!")
        print("  Please run the Gmail Excel Extractor agent first.")
        input("\nPress Enter to continue...")
        return

    print("This agent will:")
    print("  1. Read repository links from stage1.xlsx")
    print("  2. Clone and analyze each Python repository")
    print("  3. Calculate scores based on file sizes")
    print("  4. Create stage2.xlsx with scores")
    print()

    confirm = input("Continue? (y/n): ").strip().lower()
    if confirm != 'y':
        print("Cancelled.")
        return

    print("\nRunning agent...")
    script_path = "/mnt/c/courseAI/lesson19/analyze_repos.py"
    venv_python = "/mnt/c/courseAI/lesson19/venv/bin/python"

    try:
        result = subprocess.run([venv_python, script_path], check=True)
        print("\n✓ Agent completed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Agent failed with error code {e.returncode}")
    except FileNotFoundError:
        print(f"\n✗ Error: Script not found at {script_path}")

    input("\nPress Enter to continue...")

def run_stage2_grader():
    """Run the Stage2 Excel Grader agent"""
    print("\n" + "=" * 70)
    print("Running Stage2 Excel Grader Agent")
    print("=" * 70)
    print()

    # Check if stage2.xlsx exists
    if not os.path.exists("/mnt/c/courseAI/lesson19/stage2.xlsx"):
        print("✗ ERROR: stage2.xlsx not found!")
        print("  Please run the Python Repo Analyzer agent first.")
        input("\nPress Enter to continue...")
        return

    print("This agent will:")
    print("  1. Read scores from stage2.xlsx")
    print("  2. Generate celebrity-style remarks (Trump, Shahar, Dudi)")
    print("  3. Create stage3.xlsx with remarks")
    print()

    confirm = input("Continue? (y/n): ").strip().lower()
    if confirm != 'y':
        print("Cancelled.")
        return

    print("\nRunning agent...")
    script_path = "/mnt/c/courseAI/lesson19/grade_stage2.py"
    venv_python = "/mnt/c/courseAI/lesson19/venv/bin/python"

    try:
        result = subprocess.run([venv_python, script_path], check=True)
        print("\n✓ Agent completed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"\n✗ Agent failed with error code {e.returncode}")
    except FileNotFoundError:
        print(f"\n✗ Error: Script not found at {script_path}")

    input("\nPress Enter to continue...")

def run_email_sender():
    """Run the Homework Email Sender agent"""
    print("\n" + "=" * 70)
    print("Homework Email Sender")
    print("=" * 70)
    print()

    # Check if stage3.xlsx exists
    if not os.path.exists("/mnt/c/courseAI/lesson19/stage3.xlsx"):
        print("✗ ERROR: stage3.xlsx not found!")
        print("  Please run the Stage2 Excel Grader agent first.")
        input("\nPress Enter to continue...")
        return

    print("Email Details:")
    print("  From: boazelbom@gmail.com")
    print("  To: boaz.elbom@kyndryl.com")
    print("  Subject: lesson 19")
    print("  Attachment: stage3.xlsx")
    print()
    print("Note: Due to OAuth limitations, you'll need to:")
    print("  1. Open the email_content.txt file")
    print("  2. Manually create and send the email via Gmail")
    print()

    if os.path.exists("/mnt/c/courseAI/lesson19/email_content.txt"):
        print("✓ Email content is ready at: email_content.txt")
    else:
        print("✗ Email content not found. Creating it now...")
        script_path = "/mnt/c/courseAI/lesson19/create_email_content.py"
        venv_python = "/mnt/c/courseAI/lesson19/venv/bin/python"
        try:
            subprocess.run([venv_python, script_path], check=True)
        except:
            print("✗ Failed to create email content")

    input("\nPress Enter to continue...")

def main():
    """Main program loop"""
    while True:
        clear_screen()
        print_header()
        print_menu()

        try:
            choice = input("Select an option (0-5): ").strip()

            if choice == '1':
                run_gmail_extractor()
            elif choice == '2':
                run_repo_analyzer()
            elif choice == '3':
                run_stage2_grader()
            elif choice == '4':
                run_email_sender()
            elif choice == '5':
                view_status()
            elif choice == '0':
                print("\nExiting... Goodbye!")
                sys.exit(0)
            else:
                print("\nInvalid option. Please try again.")
                input("Press Enter to continue...")

        except KeyboardInterrupt:
            print("\n\nExiting... Goodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"\nAn error occurred: {e}")
            input("Press Enter to continue...")

if __name__ == '__main__':
    main()
