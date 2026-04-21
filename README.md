# 🐍 Python Web Crawler
An automated tool built with Python to scrape book data across multiple pages.

## Features
- **Pagination:** Automatically finds and follows the "Next" page link.
- **Data Extraction:** Pulls full Title, Price, and Star Rating using BeautifulSoup4.
- **Best Practices:** Includes User-Agent headers and rate-limiting (time.sleep).

## How to Run
1. Install requirements: `pip install requests beautifulsoup4`
2. Run the script: `python your_script_name.py`

## Ethics Statement
This project was built strictly for educational purposes. It follows the rules set in the site's  and implements rate-limiting to ensure no disruption to the host service.robots.txt