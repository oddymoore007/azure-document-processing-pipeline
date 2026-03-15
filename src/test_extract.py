import os
from src.extract import extract_batch
from src.transform import transform_data
from src.validate import validate_data
from src.excel_report import generate_excel_report

# Extract
def test_extract():

    zip_path = "data/raw/batch_001.zip"

    df = extract_batch(zip_path)
# Transform
    df = transform_data(df)
# Validate
    errors = validate_data(df)

# Excel Reporting
    generate_excel_report(
    df,
    errors,
    "data/processed/report.xlsx"
)

    print(df.info())

    print(df.head())

    print("\nValidation Results")

    print(errors.head())

    print("Total errors:",len(errors))


if __name__ == "__main__":

    test_extract()