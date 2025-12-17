import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

BASE_URL = "https://www.shl.com"
CATALOG_URL = "https://www.shl.com/products/product-catalog/"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

PAGE_SIZE = 12

def scrape_section(test_type, max_pages):
    results = []

    for page in range(max_pages):
        start = page * PAGE_SIZE
        params = {
            "start": start,
            "type": test_type
        }

        print(f"Scraping type={test_type}, start={start}")

        resp = requests.get(
            CATALOG_URL,
            params=params,
            headers=HEADERS,
            timeout=30
        )
        resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "html.parser")

        # 🔥 Correct selector: individual test links
        links = soup.find_all("a", href=True)
        page_results = 0

        for a in links:
            href = a["href"]
            if "/products/product-catalog/view/" in href:
                name = a.get_text(strip=True)
                if not name:
                    continue

                url = BASE_URL + href

                results.append({
                    "assessment_name": name,
                    "assessment_url": url,
                    "catalog_type": test_type
                })
                page_results += 1

        if page_results == 0:
            print("No results found on this page, stopping section.")
            break

        time.sleep(1)

    return results


def main():
    all_results = []

    # Section 1: type=1 (≈36 pages)
    all_results.extend(scrape_section(test_type=1, max_pages=40))

    # Section 2: type=2 (≈12 pages)
    all_results.extend(scrape_section(test_type=2, max_pages=15))

    df = pd.DataFrame(all_results)

    if df.empty:
        print("❌ No data scraped. Check selectors.")
        return

    df.drop_duplicates(subset=["assessment_url"], inplace=True)

    df.to_csv("data/processed/shl_individual_tests.csv", index=False)

    print("Saved to data/processed/shl_individual_tests.csv")
    print("Total individual tests:", len(df))


if __name__ == "__main__":
    main()