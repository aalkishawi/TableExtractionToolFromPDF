Extract excel tables from PDF(s) files

# extract_table.py

This script extracts a table from a PDF file and saves it as an Excel file. The table is identified by a header string supplied by the user.

## Requirements

- pdfplumber
- pandas
- openpyxl

Install dependencies:

```bash
pip install pdfplumber pandas openpyxl
```

## Usage

```bash
python extract_table.py input.pdf "Header Name" output.xlsx
```

The script searches each table in the PDF until it finds one whose first row contains the provided header string. The first matching table is written to the specified Excel file.
