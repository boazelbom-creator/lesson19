#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stage2 Excel Grader - Standalone Version
Adds celebrity-style remarks to stage2.xlsx based on scores
"""

import pandas as pd
import os

def get_trump_remark(score):
    """Generate Trump-style remark based on score"""
    if score >= 70:
        return "TREMENDOUS work! Absolutely FANTASTIC performance - one of the BEST scores I've EVER seen! You're a WINNER, a real CHAMPION! This is INCREDIBLE achievement, believe me. Nobody does homework like you do homework. MAGNIFICENT! Keep up the AMAZING work! 👏"
    elif score >= 50:
        return "GREAT job! Really GREAT! You're doing GOOD work here - very GOOD! Not the best, but definitely SOLID performance. You're on your way to being a CHAMPION! Keep pushing, keep winning! 💪"
    elif score >= 30:
        return "Okay, okay - not BAD! You've got POTENTIAL, real POTENTIAL! But we can do BETTER, much BETTER! You need to step it up, make it GREAT! I know you can do it. Winners never quit! 🔥"
    else:
        return "This is ROUGH - really ROUGH. But you know what? FAILURE is part of SUCCESS! The BIGGEST winners all failed first. Learn from this and BOUNCE BACK! You can be a WINNER too, believe me! 💪"

def get_shahar_remark(score):
    """Generate Shahar Hason-style remark based on score"""
    if score >= 70:
        return "Here's what I'm seeing: exceptional performance that demonstrates deep understanding. This is the kind of work that creates real impact. The question I find myself asking is: what's your next challenge? How will you build on this success? Excellent work on reaching this milestone."
    elif score >= 50:
        return "I've been thinking about your results. There's solid foundation here - clear evidence of understanding and effort. The strategic question becomes: where can we optimize? What patterns emerge that we can leverage for even better outcomes? Good progress overall."
    elif score >= 30:
        return "Here's what stands out: you're making progress, but there's untapped potential. The key question isn't just what went wrong - it's what insights can we extract? How do we iterate and improve? This is a learning moment. What specific areas need focus?"
    else:
        return "I've seen situations like this before. The key question isn't what happened - it's what we learn and how we adapt. What insights can you extract from this? Where were the blockers? Let's approach this systematically and identify the path forward. Growth comes from understanding gaps."

def get_dudi_remark(score):
    """Generate Dudi Amsalem-style remark based on score"""
    if score >= 70:
        return "Let me tell you something - this is what excellence looks like! I see the dedication, the effort, the passion. You're not just doing the work, you're mastering it. This moment? This is your moment to shine. Keep this fire burning, my friend! Proud of you! 🙌"
    elif score >= 50:
        return "Here's what I know: you're putting in the work, and it shows. This is good, really good. But I've seen what you're capable of, and I know there's even more inside you. Keep pushing, keep growing. You're on the right path! 💪"
    elif score >= 30:
        return "Let me be real with you - this is a learning moment. But here's the thing: every master was once a beginner. Every champion faced setbacks. The question is: what are you going to do about it? I believe in you. Now go prove me right! 🔥"
    else:
        return "Here's what I want you to hear: this moment doesn't define you. I've failed more times than I can count, and each failure taught me something critical. This is your learning moment. What do you need? Help? Time? Resources? Ask for it. Let's turn this around together! ❤️"

def get_remark_for_row(score, row_idx):
    """Get one celebrity remark based on score and row index"""
    # Determine which celebrity based on score range
    if score > 85:
        celebrity = "Trump"
        remark = get_trump_remark(score)
    elif score >= 50:
        celebrity = "Shahar Hason"
        remark = get_shahar_remark(score)
    else:
        celebrity = "Dudi Amsalem"
        remark = get_dudi_remark(score)

    return f"[{celebrity}] {remark}"

def main():
    """Main function to process stage2 and create stage3"""
    input_file = '/mnt/c/courseAI/lesson19/stage2.xlsx'
    output_file = '/mnt/c/courseAI/lesson19/stage3.xlsx'

    print("=" * 70)
    print("Stage2 Excel Grader - Celebrity Remarks Generator")
    print("=" * 70)
    print()

    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"✗ ERROR: {input_file} not found!")
        print("Please run the Python Repo Analyzer agent first.")
        return

    print(f"Reading: {input_file}")
    df = pd.read_excel(input_file)

    print(f"Found {len(df)} rows to process")
    print()

    # Generate remarks for each row
    remarks = []
    for idx, row in df.iterrows():
        score = row['Score']

        if isinstance(score, str):
            # Handle error cases
            remark = "Unable to generate remarks due to analysis error."
        else:
            remark = get_remark_for_row(score, idx)

        remarks.append(remark)
        print(f"  ✓ Generated remark for row {idx+1} (Score: {score})")

    # Add remarks column
    df['Remarks'] = remarks

    # Save to stage3
    print()
    print(f"Saving: {output_file}")
    df.to_excel(output_file, index=False)

    print()
    print("=" * 70)
    print("SUCCESS!")
    print("=" * 70)
    print(f"✓ stage3.xlsx created successfully")
    print(f"✓ Total rows processed: {len(df)}")
    print(f"✓ Location: {output_file}")
    print()
    print("Celebrity assignment by score:")
    print("  • Score > 85%: Trump (bold, superlative-driven)")
    print("  • Score 50-85%: Shahar Hason (thoughtful, strategic)")
    print("  • Score < 50%: Dudi Amsalem (warm, authentic)")
    print()

if __name__ == '__main__':
    main()
