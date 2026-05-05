import json
import time
from datetime import datetime
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

# ── Settings ─────────────────────────────────────────────────────────────
BASE_URL = "https://www.avis-verifies.com/avis-clients/groupama.fr"
OUTPUT_PATH = "reviews_groupama_final.jsonl"

# ── Test settings ────────────────────────────────────────────────────────
TEST_MODE = False  # Set as False to activate a limit amount of page to test
LIMIT_TEST = 8
# ──────────────────────────────────────────────────────────────────────────────

def parse_reviews_from_html(html: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    reviews = []
    containers = soup.select("li.skp-review-item")

    for container in containers:
        # 1. TEXT
        text_el = container.select_one("p.skp-review-item__text")
        text = text_el.get_text(strip=True) if text_el else ""

        # 2. RATINGS
        rating = None
        rating_el = container.select_one("div[data-rating]")
        if rating_el:
            rating = rating_el.get("data-rating")

        # 3. DATE
        date_el = container.select_one("p.skp-review-item__summary")
        date_exp = date_el.get_text(strip=True).replace("Expérience du:", "").strip() if date_el else ""

        if text:
            reviews.append({
                "rating": rating,
                "review_text": text,
                "date_experience": date_exp,
                "author": "Anonyme",
            })
    return reviews

def scrape():
    all_reviews = []
    max_pages = LIMIT_TEST if TEST_MODE else 9999 
    
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        print(f"🚀 Scrapping begins (Test mode : {TEST_MODE})")
        page.goto(BASE_URL, wait_until="networkidle")
        
        page_count = 1
        while page_count <= max_pages:
            print(f"📄 Page {page_count} under process... (URL: {page.url})")
            
            # Waiting for reviews to load
            try:
                page.wait_for_selector("li.skp-review-item", timeout=10000)
            except:
                print(f"⚠️ No roviews found on page {page_count}.")
                break
            
            # Parsing
            new_reviews = parse_reviews_from_html(page.content())
            all_reviews.extend(new_reviews)
            print(f"   ✅ {len(new_reviews)} avis ajoutés.")

            # Handling page movement using "next page" button
            next_arrow = page.locator("a[aria-label='Aller à la page suivante']")
            
            if next_arrow.is_visible() and page_count < max_pages:
                next_arrow.click()
                page_count += 1
                page.wait_for_load_state("networkidle")
                time.sleep(1.5) 
            else:
                if page_count >= max_pages:
                    print(f"🛑 Stop :  {max_pages} pages have been scraped.")
                else:
                    print("🏁 End : No more pages to scrap.")
                break

        browser.close()

    # JSONL export
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        for r in all_reviews:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    
    print(f"\n✨ Scrapping ended : {len(all_reviews)} reviews in {OUTPUT_PATH}")

if __name__ == "__main__":
    scrape()