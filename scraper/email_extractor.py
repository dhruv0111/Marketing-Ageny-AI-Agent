import re
import requests
from urllib.parse import urljoin

EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; LeadGenBot/1.0)"
}

def extract_emails_from_url(url):
    emails = set()

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        emails.update(re.findall(EMAIL_REGEX, response.text))
    except:
        pass

    # Try /contact page
    try:
        contact_url = urljoin(url, "/contact")
        response = requests.get(contact_url, headers=HEADERS, timeout=10)
        emails.update(re.findall(EMAIL_REGEX, response.text))
    except:
        pass

    # Filter junk emails
    filtered = [
        e for e in emails
        if not any(x in e.lower() for x in ["example", "test", "gmail", "yahoo"])
    ]

    return list(filtered)
