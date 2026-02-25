from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_followup_email(agency_name, followup_number=1):
    if followup_number == 1:
        prompt = f"""
Write a polite follow-up email to a marketing agency owner.

Agency: {agency_name}

Purpose:
- Gentle reminder
- Professional tone
- No pressure

Max 60 words.
"""
    else:
        prompt = f"""
Write a final follow-up email to a marketing agency owner.

Agency: {agency_name}

Tone:
- Friendly
- Respectful
- Last touchpoint

Max 60 words.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5
    )

    return response.choices[0].message.content.strip()
