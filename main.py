import pandas as pd

from scraper.google_maps_scraper import scrape_marketing_agencies
from scraper.email_extractor import extract_emails_from_url

from ai.email_writer import generate_email
from ai.followup_writer import generate_followup_email


SEARCH_QUERY = "marketing agency in New York USA"
MAX_RESULTS = 10


def main():
    print("🔍 Scraping Google Maps...")
    leads = scrape_marketing_agencies(SEARCH_QUERY, max_results=MAX_RESULTS)

    final_data = []

    print("✉️ Extracting emails + generating AI emails + follow-ups...\n")

    for lead in leads:
        emails = extract_emails_from_url(lead["website"])

        # ✅ Industry rule: never drop leads
        if not emails:
            emails = ["NOT_FOUND"]

        for email in emails:
            initial_email = generate_email(
                agency_name=lead["agency_name"],
                website=lead["website"],
                location=lead["location"]
            )

            followup_day_3 = generate_followup_email(
                agency_name=lead["agency_name"],
                followup_number=1
            )

            followup_day_7 = generate_followup_email(
                agency_name=lead["agency_name"],
                followup_number=2
            )

            final_data.append({
                "agency_name": lead["agency_name"],
                "website": lead["website"],
                "location": lead["location"],
                "contact_email": email,
                "initial_email": initial_email,
                "followup_day_3": followup_day_3,
                "followup_day_7": followup_day_7
            })

    df = pd.DataFrame(final_data)
    df.to_csv("data/final_output.csv", index=False)

    print("✅ Done! Saved to data/final_output.csv")


if __name__ == "__main__":
    main()

