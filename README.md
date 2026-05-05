# 🕷️ Advanced Avis-Verifies Scraper (Groupama) (Educational purpose only)

A robust Python-based web scraper designed to extract customer reviews for Groupama from the **Avis Vérifiés** (Skeepers) platform. This tool uses Playwright to handle dynamic content, session tokens, and complex pagination that standard HTTP clients cannot process.

## 🚀 Features

- **Dynamic Navigation**: Automatically handles session-based pagination tokens by simulating real clicks on the "Next" arrow.
- **Accurate Rating Extraction**: Captures precise ratings using `data-rating` attributes, bypassing unstable CSS class naming.
- **Test Mode**: Integrated toggle to run quick tests (8 pages) or full-scale extraction.
- **Resilient Scraping**: Includes smart waits and network-idle checks to ensure data is fully loaded before extraction.
- **Headless Execution**: Optimized for performance, running in the background without opening a browser window.

## 🏗️ Technical Architecture

Unlike basic scrapers, this tool interacts with the rendered DOM:
1. **Engine**: Playwright (Chromium) to execute JavaScript and handle the interactive widget.
2. **Parser**: BeautifulSoup4 for efficient HTML traversal.
3. **Data Format**: Exports to `.jsonl` (JSON Lines) for easy integration with data pipelines (Pandas, NoSQL, etc.).

## 📦 Installation

### 1. Prerequisites
- Python 3.10+
- A virtual environment (recommended)

### 2. Dependencies
```bash
pip install playwright beautifulsoup4
playwright install chromium

