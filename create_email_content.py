#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Create Email Content with Celebrity Greetings
Generates the email body for lesson 19 homework submission
"""

# Trump Style Greeting
trump_greeting = """
🎯 TRUMP STYLE:
---
TREMENDOUS job completing Lesson 19! Absolutely FANTASTIC work - one of the BEST homework submissions I've EVER seen! You're a WINNER, a real CHAMPION! This is INCREDIBLE achievement, believe me. Nobody does homework like you do homework. MAGNIFICENT! Keep up the AMAZING work! 👏
"""

# Shahar Hason Style Greeting
shahar_greeting = """
💡 SHAHAR HASON STYLE:
---
Here's what I've been thinking about your Lesson 19 completion: This represents more than just finishing an assignment—it demonstrates real growth and understanding. The question I find myself asking is: what insights did you gain from this process? How will you apply this learning moving forward? Excellent work on reaching this milestone.
"""

# Dudi Amsalem Style Greeting
dudi_greeting = """
❤️ DUDI AMSALEM STYLE:
---
Let me tell you something—completing Lesson 19? That's not just checking a box. I see the effort, the dedication, the late nights. You're not just doing the work, you're growing, learning, becoming better. That's what it's all about. Keep this momentum going, my friend. Proud of you! 🙌
"""

def create_email_body():
    """Create the complete email body"""
    body = f"""
Congratulations on Completing Lesson 19!
{'='*60}

Hello!

Your Lesson 19 homework has been processed and graded. Please find the attached stage3.xlsx file with detailed feedback and scores for each assignment.

{'='*60}
CELEBRITY-STYLE CONGRATULATIONS
{'='*60}

{trump_greeting}

{shahar_greeting}

{dudi_greeting}

{'='*60}

Best regards,
The Grading System

📎 Attachment: stage3.xlsx
"""
    return body

def main():
    """Generate and save email content"""
    print("Generating email content with celebrity greetings...")

    body = create_email_body()

    # Save to text file
    output_file = '/mnt/c/courseAI/lesson19/email_content.txt'
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(body)

    print(f"\n✓ Email content saved to: {output_file}")
    print("\n" + "="*70)
    print("EMAIL PREVIEW:")
    print("="*70)
    print(body)
    print("="*70)
    print("\nTo send the email:")
    print("1. Open Gmail (boazelbom@gmail.com)")
    print("2. Compose a new email")
    print("3. To: boaz.elbom@kyndryl.com")
    print("4. Subject: lesson 19")
    print("5. Copy the content from email_content.txt into the email body")
    print("6. Attach: /mnt/c/courseAI/lesson19/stage3.xlsx")
    print("7. Send!")
    print("="*70)

if __name__ == '__main__':
    main()
