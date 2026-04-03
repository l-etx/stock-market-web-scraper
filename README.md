# Brazilian Stock Market Screener

A Python CLI tool that scrapes financial indicators from the web, applies a multi-step value-investing filter, and exports the top 20 most attractive Brazilian stocks to an `.xlsx` file — ready for your monthly portfolio review.

![Usage demo](docs/br_stock_usage.gif)

---

## How It Works

The tool automates a stock screening workflow based on fundamental analysis:

1. **Scrapes** financial data for all publicly traded Brazilian stocks using Selenium
2. **Parses** the raw data into a Pandas DataFrame
3. **Filters** stocks through a sequence of value-investing rules (see below)
4. **Exports** the resulting top 20 stocks to an Excel file

### Screening Criteria

| Filter | Rationale |
|--------|-----------|
| Minimum **Financial Volume** ≥ 1,000,000 | Higher volume means better liquidity — easier to buy and sell |
| Positive **EBIT Margin** | Negative EBIT margin indicates the company is not operationally profitable |
| Sort by **EV/EBIT** ascending | Lower EV/EBIT identifies cheaper stocks relative to earnings |
| Keep only the highest-volume ticker per company | Avoids duplicate exposure to the same underlying business |
| Exclude companies in **bankruptcy** | Filters out stocks flagged with recovery proceedings |

The output is the 20 cheapest, most liquid, operationally profitable stocks on the Brazilian market — a reasonable monthly shortlist for a diversified equity portfolio.

## Requirements

- Python 3.10+
- Google Chrome + [ChromeDriver](https://chromedriver.chromium.org/) (matching your Chrome version)

## Installation

```bash
git clone https://github.com/l-etx/stock-market-web-scraper.git
cd stock-market-web-scraper
pip install -r requirements.txt
```

## Usage

### Run directly

```bash
python3 main.py
```

The tool will launch a browser, scrape the data, apply the filters, and save the results as an `.xlsx` file in the project directory.

### Build a standalone executable (optional)

```bash
pyinstaller --onefile --noconsole -n most_valuable_stocks main.py
```

This produces a self-contained binary under `dist/` that can be run without a Python installation.

## Running Tests

```bash
pytest tests/
```

## Project Structure

```
stock-market-web-scraper/
├── config/                  # Configuration files
├── docs/                    # Documentation assets (demo GIF, etc.)
├── pickle_dataframe/        # Cached DataFrames for offline development
├── tests/                   # pytest test suite
├── utils/                   # Utility helpers
├── main.py                  # Entry point
├── settings.py              # Global settings (USE_PICKLE_DATAFRAME, etc.)
├── web_driver.py            # Selenium scraping logic
├── dataframe_parser.py      # Raw data → Pandas DataFrame
├── local_stock_filter.py    # Financial filtering pipeline
├── local_filter.py          # Low-level filter helpers
├── web_stock_filter.py      # Web-based filter helpers
├── file_manager.py          # File I/O utilities
├── file_manager_sheet.py    # XLSX export logic
└── requirements.txt
```

## Key Dependencies

| Package | Purpose |
|---------|---------|
| `selenium` | Browser automation for scraping |
| `pandas` | Data manipulation and filtering |
| `xlsxwriter` | Excel file generation |
| `pytest` | Unit testing |
| `rich` | CLI output formatting |
| `linetimer` | Execution time logging |

## Disclaimer

This tool is intended for personal research and educational purposes. It does not constitute financial advice. Always do your own due diligence before investing.

## License

This project is released for educational and personal use. No explicit license is currently specified.
