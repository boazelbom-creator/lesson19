import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment

def generate_trump_remark(score):
    """Generate Trump-style remarks based on score"""
    if score >= 70:
        remarks = [
            "TREMENDOUS work! Absolutely INCREDIBLE performance - one of the BEST scores I've ever seen! You're a WINNER!",
            "FANTASTIC! This is what I call EXCELLENCE - nobody does it better! AMAZING job, believe me!",
            "WOW! This is SPECTACULAR - truly MAGNIFICENT! You're at the TOP, the very BEST!",
            "INCREDIBLE! This is WINNING at the highest level - PHENOMENAL performance! You're a SUPERSTAR!"
        ]
        return remarks[int(score) % 4]
    elif score >= 50:
        remarks = [
            "Good job! VERY GOOD! You're doing GREAT, but you can be even GREATER - and you will be, believe me!",
            "SOLID performance! You're GOOD, really GOOD - now let's make it FANTASTIC! You've got what it takes!",
            "NICE work! You're on the RIGHT TRACK - keep pushing and you'll be at the TOP very soon!",
            "PRETTY GOOD! I like what I'm seeing - with a bit more effort, you'll be TREMENDOUS!"
        ]
        return remarks[int(score) % 4]
    elif score >= 30:
        remarks = [
            "Okay, we need to STEP IT UP! You've got POTENTIAL - BIG potential - but we need to see MORE! Let's make it happen!",
            "Listen, this is OKAY but not GREAT. You can do MUCH BETTER - I know you can! Time to GET SERIOUS!",
            "We're in the MIDDLE here - that's not where WINNERS stay! Push HARDER and you'll get to the TOP!",
            "This needs IMPROVEMENT - but don't worry, with HARD WORK you'll get there! Let's DO THIS!"
        ]
        return remarks[int(score) % 4]
    else:
        remarks = [
            "NOT GOOD! This is DISAPPOINTING - but listen, EVERYONE has setbacks! Time to REGROUP and come back STRONGER!",
            "This is ROUGH - really ROUGH. But you know what? FAILURE is part of SUCCESS! Learn from this and BOUNCE BACK!",
            "We've got a PROBLEM here - a BIG problem. But WINNERS don't quit! Get FOCUSED and turn this around!",
            "This is NOT what we want to see - NOT AT ALL. But here's the thing: you can FIX this! Get to WORK!"
        ]
        return remarks[int(score) % 4]

def generate_shahar_remark(score):
    """Generate Shahar Hason-style remarks based on score"""
    if score >= 70:
        remarks = [
            "Here's what I'm seeing: exceptional performance that demonstrates deep understanding. This is the kind of work that creates real impact. What's your next challenge?",
            "I've been thinking about this score - it reflects not just knowledge, but true mastery. The way you approached this shows strategic thinking. How will you build on this?",
            "This is impressive work. What stands out is the clarity of execution and attention to detail. You're setting a high standard here. Where do you go from here?",
            "Let me share what I'm observing: this represents excellence in both process and outcome. The depth of understanding is clear. What insights did you gain?"
        ]
        return remarks[int(score) % 4]
    elif score >= 50:
        remarks = [
            "Here's the thing: you've built a solid foundation, and that matters. Now the question is - how do we take this to the next level? What's missing?",
            "I've been analyzing this performance, and I see real potential. You're on the right track. What would it take to push this into the excellence zone?",
            "This is good work, but here's what I'm thinking: there's room for deeper insight. What frameworks could you apply to strengthen your approach?",
            "You're doing well here. The fundamentals are in place. Now let's talk about iteration - what would version 2.0 look like?"
        ]
        return remarks[int(score) % 4]
    elif score >= 30:
        remarks = [
            "Let's look at this objectively: we're seeing partial understanding, which means there's a clear path forward. What specific areas need focus?",
            "Here's what I'm noticing: the foundation needs strengthening. But that's actionable - let's identify the gaps and address them systematically. Where do we start?",
            "I've been thinking about this result. It's telling us something important about where to invest effort. What patterns are you seeing in your approach?",
            "This score indicates we need to revisit fundamentals. That's not a setback - it's valuable feedback. How can we turn this into a learning opportunity?"
        ]
        return remarks[int(score) % 4]
    else:
        remarks = [
            "Here's what I want you to consider: this result is data, and data tells us where to improve. Let's break down what went wrong and build a recovery plan. What's step one?",
            "I've seen situations like this before. The key question isn't what happened - it's what we learn and how we adapt. What insights can you extract from this?",
            "Let me be direct: this needs significant improvement. But here's the opportunity - you now have clear feedback. How will you approach this differently?",
            "This is challenging, I know. But let's think strategically: every expert was once a beginner who didn't give up. What support do you need to turn this around?"
        ]
        return remarks[int(score) % 4]

def generate_dudi_remark(score):
    """Generate Dudi Amsalem-style remarks based on score"""
    if score >= 70:
        remarks = [
            "Let me tell you something - this is what excellence looks like! I see the dedication, the effort, the passion. You're not just doing the work, you're mastering it. Keep this fire burning!",
            "Here's the thing - scores like this don't happen by accident. This is the result of showing up, putting in the work, believing in yourself. That's the truth. You're crushing it!",
            "I learned something from your work here: when you commit fully, magic happens. This performance? It's inspiring. Don't just celebrate it - build on it!",
            "The truth is, not everyone gets here. But you did. You know why? Because you care, you push, you deliver. That's what separates good from great. Proud of you!"
        ]
        return remarks[int(score) % 4]
    elif score >= 50:
        remarks = [
            "Here's what I know for sure: you've got the fundamentals down. That matters. Now the question is - are you ready to go all in? Because that's what takes you from good to exceptional.",
            "Let me tell you what I'm seeing: solid work, real effort. But I also see untapped potential. Don't settle for good when you can be great. Push yourself - you've got more to give!",
            "The truth is, you're doing well. But 'well' isn't your ceiling - it's your foundation. What's holding you back from the next level? Figure that out, work on it, and watch what happens.",
            "Here's the thing about where you are right now - it's a good place, but it's not the destination. You're capable of more. I've seen people with less talent achieve more through sheer determination. Be that person."
        ]
        return remarks[int(score) % 4]
    elif score >= 30:
        remarks = [
            "Listen, I'm going to be honest with you - this isn't where you want to be. But here's what I've learned: every successful person has been here. The difference? They didn't stay. Get focused, get help, get better.",
            "Let me share something I learned the hard way: struggles like this are either breaking points or turning points. You choose. This score is feedback, not a verdict. What are you going to do about it?",
            "Here's the reality - you're struggling, and that's okay to admit. But it's not okay to stay there. Reach out, ask questions, put in the extra work. Your breakthrough is on the other side of this challenge.",
            "The truth is, this needs improvement. But you know what else is true? You showed up. You tried. That's where change begins. Now let's talk about what you need to succeed. Don't give up."
        ]
        return remarks[int(score) % 4]
    else:
        remarks = [
            "Look, I'm not going to sugarcoat this - this is tough. But let me tell you something I believe with all my heart: setbacks are setups for comebacks. You're not defined by this score. You're defined by what you do next. Let's figure this out together.",
            "Here's what I want you to hear: this moment doesn't define you. I've failed more times than I can count, and each failure taught me something critical. This is your learning moment. What do you need? Help? Time? Resources? Ask for it.",
            "The truth is, this hurts. I get it. But here's what I know about people who succeed - they all have stories like this. They all faced moments where they wanted to quit. They didn't. Neither should you. What's one thing you can do today to improve?",
            "Let me be real with you - this result is a wake-up call. But wake-up calls aren't punishments - they're opportunities. You have a choice right now: let this defeat you or let it define your comeback story. I'm betting on the comeback. Are you?"
        ]
        return remarks[int(score) % 4]

def combine_remarks(trump, shahar, dudi):
    """Combine three remarks into one cohesive message"""
    return f"{trump} | {shahar} | {dudi}"

def process_stage2_to_stage3(input_file, output_file):
    """Process stage2.xlsx and create stage3.xlsx with personalized remarks"""

    # Read the Excel file
    df = pd.read_excel(input_file)

    # Generate remarks for each row
    remarks = []
    for index, row in df.iterrows():
        score = row['Score']

        trump_remark = generate_trump_remark(score)
        shahar_remark = generate_shahar_remark(score)
        dudi_remark = generate_dudi_remark(score)

        combined_remark = combine_remarks(trump_remark, shahar_remark, dudi_remark)
        remarks.append(combined_remark)

    # Add the Remarks column
    df['Remarks'] = remarks

    # Write to Excel
    df.to_excel(output_file, index=False, engine='openpyxl')

    # Format the Excel file
    wb = load_workbook(output_file)
    ws = wb.active

    # Make header bold
    for cell in ws[1]:
        cell.font = Font(bold=True)

    # Auto-adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = column[0].column_letter
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except:
                pass
        adjusted_width = min(max_length + 2, 100)  # Cap at 100 for very long remarks
        ws.column_dimensions[column_letter].width = adjusted_width

    # Align text
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row):
        for cell in row:
            cell.alignment = Alignment(vertical='top', wrap_text=True)

    wb.save(output_file)

    # Return statistics
    stats = {
        'total_rows': len(df),
        'high_scores': len(df[df['Score'] >= 70]),
        'good_scores': len(df[(df['Score'] >= 50) & (df['Score'] < 70)]),
        'medium_scores': len(df[(df['Score'] >= 30) & (df['Score'] < 50)]),
        'low_scores': len(df[df['Score'] < 30])
    }

    return stats

if __name__ == "__main__":
    input_file = '/mnt/c/courseAI/lesson19/stage2.xlsx'
    output_file = '/mnt/c/courseAI/lesson19/stage3.xlsx'

    stats = process_stage2_to_stage3(input_file, output_file)

    print("=" * 80)
    print("STAGE 2 TO STAGE 3 PROCESSING COMPLETE")
    print("=" * 80)
    print(f"\nTotal rows processed: {stats['total_rows']}")
    print(f"\nScore Distribution:")
    print(f"  >= 70% (Highly Positive): {stats['high_scores']} rows")
    print(f"  >= 50% (Positive with Encouragement): {stats['good_scores']} rows")
    print(f"  >= 30% (Constructive Feedback): {stats['medium_scores']} rows")
    print(f"  < 30% (Encouraging with Improvement): {stats['low_scores']} rows")
    print(f"\nOutput file created: {output_file}")
    print("=" * 80)
