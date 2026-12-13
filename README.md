# Custom Web Scraper

A Python web scraping project that collects book information from Books to Scrape using Requests, BeautifulSoup and Pandas.

## Features

- Scrapes book titles
- Extracts prices, ratings and availability
- Automatically navigates through 50 pages using pagination
- Collects 1,000 books
- Includes request delays and error handling
- Exports the collected data to a CSV file

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

## How to Run

Run the following command:

```bash
python main.py
```

The scraped data will be saved in `books.csv`.

## Website

[Books to Scrape](https://books.toscrape.com/)

## Note

This project uses Books to Scrape, a website designed for practising web scraping.