from playwright.sync_api import sync_playwright
import time


def scrape_marketing_agencies(search_query, max_results=10):
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=100  # human-like delay
        )

        context = browser.new_context()
        page = context.new_page()

        print("🌍 Opening Google Maps...")
        page.goto("https://www.google.com/maps", timeout=60000)

        # ✅ Wait for any input (Maps UI ready)
        page.wait_for_selector("input", timeout=60000)
        page.wait_for_timeout(4000)

        # ✅ Accept cookies if popup appears
        try:
            page.locator("button:has-text('Accept all')").click(timeout=5000)
            print("✅ Cookies accepted")
            page.wait_for_timeout(2000)
        except:
            pass

        # ✅ Find search box using robust selector strategy
        search_box = None
        selectors = [
            "input#searchboxinput",
            "input[aria-label='Search Google Maps']",
            "input[placeholder*='Search']",
            "input"
        ]

        for selector in selectors:
            try:
                candidate = page.locator(selector).first
                candidate.wait_for(timeout=5000)
                search_box = candidate
                break
            except:
                continue

        if not search_box:
            raise Exception("❌ Search box not found on Google Maps")

        print(f"🔍 Searching: {search_query}")

        # ✅ INDUSTRY-SAFE SEARCH (NO CLICK)
        search_box.focus()
        page.keyboard.type(search_query, delay=120)
        page.keyboard.press("Enter")

        page.wait_for_timeout(8000)

        # ✅ Scroll results panel
        feed = page.locator("div[role='feed']")
        previous_count = 0

        for _ in range(6):
            page.mouse.wheel(0, 6000)
            time.sleep(2)

            listings = page.locator("div[role='article']")
            count = listings.count()

            if count == previous_count:
                break
            previous_count = count

        listings = page.locator("div[role='article']")
        total = min(listings.count(), max_results)

        print(f"📍 Found {total} agencies")

        for i in range(total):
            listing = listings.nth(i)
            listing.click()
            page.wait_for_timeout(5000)

            try:
                name = page.locator("h1").inner_text(timeout=3000).replace("\n", "").strip()
            except:
                name = ""

            try:
                website = page.locator("a[data-item-id='authority']").inner_text(timeout=3000)
            except:
                website = ""

            try:
                location = page.locator("button[data-item-id='address']").inner_text(timeout=3000)
                location = location.replace("\n", " ").strip()

            except:
                location = ""

            if website:
                results.append({
                    "agency_name": name,
                    "website": website,
                    "location": location
                })

        browser.close()

    return results
