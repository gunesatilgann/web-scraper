# 📚 Book Scraper Bot (Python)

Hi there! 👋 This project is a Python-based web scraper built to demonstrate how to extract data from websites programmatically.

It targets `books.toscrape.com` as an example, scraping book titles and prices, and exports the clean data into an **Excel (.xlsx)** report for further analysis.

## 🚀 Features

* **Modular Architecture:** The code is not cluttered in a single file; `Network` (connection) and `Parser` (extraction) logic are separated into distinct modules.
* **Realistic Scraping:** Includes `User-Agent` headers to mimic a real browser request.
* **Error Handling:** Robust `try-except` blocks ensure the program doesn't crash on connection failures or missing data.
* **Data Export:** Extracted data is structured and saved as an Excel file using the `Pandas` library.

## 🛠️ Tech Stack

* **Python 3.x**
* **Requests:** For handling HTTP requests.
* **BeautifulSoup4:** For parsing HTML content.
* **Pandas:** For data manipulation and Excel export.

## 📂 Project Structure

```text
📁 book-scraper/
├── 📂 core/
│   ├── __init__.py
│   ├── network_manager.py  # Handles HTTP requests (The Courier)
│   └── data_parser.py      # Handles data extraction (The Chef)
├── 📂 output/              # Directory for the generated Excel files
├── main.py                 # Entry point of the application
├── requirements.txt        # List of dependencies
└── README.md               # Project documentation



⚙️ Installation
1.Clone or download the repository to your local machine.
2.Install the required dependencies using pip:

pip install -r requirements.txt

▶️ Usage
Open your terminal in the project directory and run the main script:
python main.py

Once finished, you will find the generated books.xlsx file inside the output directory. 🎉

🔮 Future Improvements (To-Do)
[ ] Pagination: Add logic to scrape all pages ("Next" button), not just the first one.

[ ] Detail Scraping: Visit individual product pages to get stock availability and descriptions.

[ ] Database Integration: Save data to a local database (SQLite) instead of Excel.

This project is for educational purposes. 💻