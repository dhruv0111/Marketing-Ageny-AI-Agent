from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_email(agency_name, website, location):
    prompt = f"""
You are an assistant helping marketing agencies get more clients.

Write a short, professional cold email to a marketing agency owner.

Agency name: {agency_name}
Website: {website}
Location: {location}

Offer: AI-powered lead generation & outreach automation.

Rules:
- Friendly, professional tone
- Max 80 words
- No spammy language
- End with a soft question
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.6
    )

    return response.choices[0].message.content.strip()
