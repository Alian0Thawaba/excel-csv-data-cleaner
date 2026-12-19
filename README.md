# Automated Excel & CSV Data Cleaner (Python)

A lightweight Python automation tool built with **pandas** and **openpyxl** that transforms messy raw CSV/Excel sales records into a clean, professionally formatted Excel report with an executive summary sheet.

## Key Problems Solved
- **Duplicate Removal:** Automatically detects and drops duplicate order records.
- **Text & Whitespace Cleanup:** Trims leading/trailing spaces and standardizes inconsistent capitalization (`Title Case`).
- **Date & Currency Standardization:** Converts mixed date formats into `YYYY-MM-DD` and strips currency symbols (`$`, `,`) for accurate numeric calculations.
- **Missing Data Handling:** Flags missing regions as `Unknown` and filters incomplete records.
- **Executive Excel Formatting:** Exports a multi-sheet `.xlsx` workbook with styled headers, auto-fitted columns, frozen header rows, and currency formatting.

## Project Structure
- `generate_sample.py` – Generates a sample messy dataset (`raw_sales_data.csv`) for testing.
- `clean_data.py` – Runs the full cleaning pipeline and generates `cleaned_sales_report.xlsx`.
- `requirements.txt` – Python dependencies.

## How to Run
```bash
pip install -r requirements.txt
python generate_sample.py
python clean_data.py
