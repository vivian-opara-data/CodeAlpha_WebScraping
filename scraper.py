
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse

import pandas as pd
import requests
from bs4 import BeautifulSoup


# Project paths
BASE_DIR = Path(__file__).resolve().parent
OUTPUT_FOLDER = BASE_DIR / "data" / "raw"

# World Bank Global Findex download page
SOURCE_URL = (
    "https://www.worldbank.org/en/publication/"
    "globalfindex/download-data"
)

# Request settings
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; StudentResearchProject/1.0)"
}

TIMEOUT = 30


def scrape_download_links():
    """Extract downloadable dataset links from the World Bank page."""

    print("Connecting to the World Bank website...")

    response = requests.get(
        SOURCE_URL,
        headers=HEADERS,
        timeout=TIMEOUT
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    scraped_at = datetime.now(timezone.utc).isoformat()

    resources = []

    for link in soup.find_all("a", href=True):
        resource_name = link.get_text(" ", strip=True)
        resource_url = urljoin(SOURCE_URL, link["href"])

        file_path = urlparse(resource_url).path.lower()

        if file_path.endswith((".csv", ".xlsx", ".dta")):
            file_type = Path(file_path).suffix

            resources.append({
                "resource_name": resource_name,
                "file_type": file_type,
                "resource_url": resource_url,
                "source_page": SOURCE_URL,
                "scraped_at_utc": scraped_at
            })

    if not resources:
        raise RuntimeError(
            "No downloadable dataset links were found. "
            "The website structure may have changed."
        )

    return resources


def save_scraped_links(resources):
    """Save the extracted download links as a CSV file."""

    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    links_df = pd.DataFrame(resources)

    output_path = OUTPUT_FOLDER / "global_findex_download_links.csv"

    links_df.to_csv(output_path, index=False)

    print(f"\nScraped {len(links_df)} downloadable resources.")
    print(f"Saved links to: {output_path}")

    print("\nExtracted resources:")
    print(links_df[["resource_name", "file_type"]].to_string(index=False))

    return links_df


def download_country_level_csv(links_df):
    """Download the official country-level CSV dataset."""

    csv_links = links_df[
        links_df["file_type"] == ".csv"
    ]

    if csv_links.empty:
        raise RuntimeError(
            "The country-level CSV download link was not found."
        )

    csv_url = csv_links.iloc[0]["resource_url"]

    print("\nDownloading the Global Findex CSV dataset...")

    response = requests.get(
        csv_url,
        headers=HEADERS,
        timeout=TIMEOUT,
        stream=True
    )

    response.raise_for_status()

    output_path = OUTPUT_FOLDER / "global_findex_2025.csv"

    with open(output_path, "wb") as file:
        for chunk in response.iter_content(chunk_size=1024 * 1024):
            if chunk:
                file.write(chunk)

    if output_path.stat().st_size == 0:
        output_path.unlink()
        raise RuntimeError("The downloaded file is empty.")

    print("\nDownload completed successfully.")
    print(f"Dataset saved to: {output_path}")
    print(f"File size: {output_path.stat().st_size:,} bytes")


def main():
    print("=" * 55)
    print("WORLD BANK GLOBAL FINDEX WEB SCRAPER")
    print("=" * 55)

    resources = scrape_download_links()

    links_df = save_scraped_links(resources)

    download_country_level_csv(links_df)

    print("\nAll scraping tasks completed.")


if __name__ == "__main__":
    main()
