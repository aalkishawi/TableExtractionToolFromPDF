import argparse
import pdfplumber
import pandas as pd

def extract_table(pdf_path: str, header: str, output_path: str) -> bool:
    """Extract the first table containing *header* from the PDF.

    Parameters
    ----------
    pdf_path: Path to the PDF file.
    header: Table header string to search for (must match a cell in the first row).
    output_path: Path where the resulting Excel file will be saved.

    Returns
    -------
    bool
        True if a matching table was found and saved, False otherwise.
    """
    with pdfplumber.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            tables = page.extract_tables()
            for table in tables:
                if not table:
                    continue
                headers = table[0]
                if header in headers:
                    df = pd.DataFrame(table[1:], columns=headers)
                    df.to_excel(output_path, index=False)
                    return True
    return False

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract a table from a PDF by matching a header and export to Excel"
    )
    parser.add_argument("pdf", help="Path to the PDF file")
    parser.add_argument(
        "header",
        help="Header string used to identify the desired table (must match a cell in the first row)",
    )
    parser.add_argument("output", help="Path to the output Excel file")
    args = parser.parse_args()

    if extract_table(args.pdf, args.header, args.output):
        print(f"Table saved to {args.output}")
    else:
        print(f"Table with header '{args.header}' not found")

if __name__ == "__main__":
    main()
