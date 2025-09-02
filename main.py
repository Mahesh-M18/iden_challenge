import json
import time
from playwright.sync_api import sync_playwright

BASE_URL = "https://hiring.idenhq.com"
EMAIL = "m.mahesh@campusuvce.in"
PASSWORD = "lQzbV8W3"

def login(page):
    page.goto(BASE_URL, wait_until="domcontentloaded")

    # Fill credentials
    page.fill("input[type='email']", EMAIL)
    page.fill("input[type='password']", PASSWORD)
    page.click("button:has-text('Sign in')")

    page.wait_for_load_state("networkidle")
    print("Logged in")

def navigate_to_products(page):
    # Step: Launch Challenge
    page.wait_for_selector("button:has-text('Launch Challenge')", timeout=15000)
    page.click("button:has-text('Launch Challenge')")
    time.sleep(1)

    # Step: Start Journey
    page.wait_for_selector("button:has-text('Start Journey')", timeout=15000)
    page.click("button:has-text('Start Journey')")
    time.sleep(1)

    # Step: Continue Search
    page.wait_for_selector("button:has-text('Continue Search')", timeout=15000)
    page.click("button:has-text('Continue Search')")
    time.sleep(1)

    # Step: Inventory Section
    page.wait_for_selector("button:has-text('Inventory Section')", timeout=15000)
    page.click("button:has-text('Inventory Section')")
    time.sleep(2)

    print("Navigated to Product Inventory")

def extract_products(page):
    products = []

    while True:
        page.wait_for_selector(".shadow-sm", timeout=10000)
        product_cards = page.query_selector_all(".shadow-sm")

        for card in product_cards:
            try:
                product = {
                    "id": (card.query_selector("p:has-text('ID')") or card.query_selector("text=ID")).inner_text().replace("ID:", "").strip() if card.query_selector("p:has-text('ID')") else None,
                    "name": card.query_selector("h2, h3, h4").inner_text().strip() if card.query_selector("h2, h3, h4") else None,
                    "category": card.query_selector("span.bg-green-100, span.bg-blue-100, span.bg-red-100, span.bg-yellow-100").inner_text().strip() if card.query_selector("span.bg-green-100, span.bg-blue-100, span.bg-red-100, span.bg-yellow-100") else None,
                    "price": (card.query_selector("p:has-text('Price')") or card.query_selector("text=Price")).inner_text().replace("Price:", "").strip() if card.query_selector("p:has-text('Price')") else None,
                    "manufacturer": (card.query_selector("p:has-text('Manufacturer')") or card.query_selector("text=Manufacturer")).inner_text().replace("Manufacturer:", "").strip() if card.query_selector("p:has-text('Manufacturer')") else None,
                    "last_updated": (card.query_selector("p:has-text('Last Updated')") or card.query_selector("text=Last Updated")).inner_text().replace("Last Updated:", "").strip() if card.query_selector("p:has-text('Last Updated')") else None,
                    "description": (card.query_selector("p:has-text('Description')") or card.query_selector("text=Description")).inner_text().replace("Description:", "").strip() if card.query_selector("p:has-text('Description')") else None,
                    "size": (card.query_selector("p:has-text('Size')") or card.query_selector("text=Size")).inner_text().replace("Size:", "").strip() if card.query_selector("p:has-text('Size')") else None,
                    "sku": (card.query_selector("p:has-text('SKU')") or card.query_selector("text=SKU")).inner_text().replace("SKU:", "").strip() if card.query_selector("p:has-text('SKU')") else None
                }
                products.append(product)
            except Exception as e:
                print(f"Error extracting card: {e}")

        # Check for pagination "Next"
        next_btn = page.query_selector("button:has-text('Next')")
        if next_btn and not next_btn.is_disabled():
            next_btn.click()
            page.wait_for_load_state("networkidle")
            time.sleep(2)
        else:
            break

    return products

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=200)
        context = browser.new_context()
        page = context.new_page()

        login(page)
        navigate_to_products(page)
        products = extract_products(page)

        # Save products to JSON
        with open("products.json", "w", encoding="utf-8") as f:
            json.dump(products, f, indent=4, ensure_ascii=False)

        print(f"Extracted {len(products)} products saved to products.json")
        browser.close()

if __name__ == "__main__":
    main()
