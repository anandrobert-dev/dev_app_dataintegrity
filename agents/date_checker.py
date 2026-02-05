import polars as pl
from datetime import date


def run_date_checks(file_path: str) -> dict:
    """
    Reads a CSV file and performs basic date integrity checks.

    Rules:
    1. Shipment date should not be before invoice date
    2. Invoice date should not be in the future

    Returns a summary dictionary.
    """

    # Read data
    df = pl.read_csv(file_path, try_parse_dates=True)

    today = date.today()

    # Rule 1: Shipment date < Invoice date
    shipment_before_invoice = df.filter(
        pl.col("shipment_date") < pl.col("invoice_date")
    )

    # Rule 2: Invoice date in the future
    invoice_in_future = df.filter(
        pl.col("invoice_date") > today
    )

    # Save violations
    shipment_before_invoice.write_csv(
        "reports/shipment_before_invoice.csv"
    )

    invoice_in_future.write_csv(
        "reports/invoice_in_future.csv"
    )

    # Summary (this is what AI will read later)
    summary = {
        "rows_checked": df.height,
        "shipment_before_invoice": shipment_before_invoice.height,
        "invoice_in_future": invoice_in_future.height
    }

    return summary
