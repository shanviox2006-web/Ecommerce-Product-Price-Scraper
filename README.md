# Ecommerce-Product-Price-Scraper
Automated Python web scraping and market intelligence pipeline using Requests, Pandas and Matplotlib to extract, clean and visualize e-commerce product catalogs.
Automated E-Commerce Product & Pricing Scraper



An end-to-end Python web scraping and market intelligence pipeline that extracts live product catalogs from e-commerce JSON endpoints, performs automated deduplication and price analytics, and generates visual category insights.

Key Features & Results

• Direct JSON Endpoint Extraction: Uses Python requests with custom User-Agent headers and pagination limits (limit=250) to cleanly extract 210 unique products in a single fast request.
• Automated Data Cleaning (Pandas): Handles missing values, removes duplicates, converts string pricing into numeric formats, and exports structured data to pilgrim_catalog_cleaned.csv.
• Statistical Pricing Summary: Automatically computes catalog-wide metrics (Average Price: ₹882.71, Highest Priced Item: ₹25,500.00).

Category Distribution Chart


Tech Stack

• Language: Python
• Libraries: requests, pandas, matplotlib
• Output: Cleaned CSV (pilgrim_catalog_cleaned.csv) & PNG Chart (category_distribution.png)

How to Run

bash
git clone https://github.com/shanviox2006-web/Ecommerce-Product-Price-Scraper.git
cd Ecommerce-Product-Price-Scraper
pip install requests pandas matplotlib
python scraping.py
Use code with caution.
