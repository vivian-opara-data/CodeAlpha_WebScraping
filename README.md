# World Bank Global Findex Web Scraper

## Project Overview

This project uses Python to extract downloadable dataset links from the World Bank's Global Findex data download page and download the country-level dataset for further analysis.

The Global Findex database provides information on financial inclusion, including account ownership, digital payments, savings, borrowing and access to financial services.

## Project Objectives

- Retrieve the World Bank Global Findex download webpage.
- Extract available downloadable dataset links from the webpage.
- Collect information about each resource, including its name, file type and download URL.
- Save the extracted resource information in a CSV file.
- Download the official country-level CSV dataset.

## Tools and Libraries

- Python
- Requests
- Beautiful Soup
- Pandas
- Visual Studio Code

## Project Structure

```text
CodeAlpha_WebScraping/
│
├── data/
│   ├── processed/
│   └── raw/
│       ├── global_findex_download_links.csv
│       └── global_findex_2025.csv
│
├── scraper.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Data Source

**World Bank — Global Findex Database**

Official download page:  
https://www.worldbank.org/en/publication/globalfindex/download-data

The scraper extracts downloadable resource links from this webpage. It then downloads the country-level CSV file using the extracted link.

The indicator data itself is downloaded from the official resource; it is not individually scraped from the webpage.

## How the Scraper Works

1. Sends an HTTP request to the World Bank download page.
2. Parses the webpage's HTML using Beautiful Soup.
3. Identifies links pointing to CSV, Excel and Stata files.
4. Extracts the resource name, file extension and download URL.
5. Saves the extracted information as `global_findex_download_links.csv`.
6. Downloads the country-level CSV dataset as `global_findex_2025.csv`.

## Installation and Usage

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd CodeAlpha_WebScraping
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the scraper

```bash
python scraper.py
```

The extracted links and downloaded dataset will be saved in the `data/raw/` directory.

## Dataset Verification

The downloaded dataset was successfully loaded and inspected using Pandas.

- **Rows:** 8,577
- **Columns:** 438
- **Nigeria records:** Present
- **Nigeria survey years:** 2011, 2014, 2017, 2021 and 2024
- **Duplicate rows:** 0

The dataset contains country-level financial inclusion indicators and demographic breakdowns.

## Author

Vivian Opara

## Internship

CodeAlpha — Data Analytics Internship
