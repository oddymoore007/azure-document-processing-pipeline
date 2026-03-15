import os
import pandas as pd

from src.extract import extract_batch
from src.transform import transform_data
from src.validate import validate_data
from src.excel_report import generate_excel_report
from src.sql_loader import load_to_sql
from src.logger import setup_logger

RAW_FOLDER = "data/raw"

PROCESSED_FOLDER = "data/processed"


def run_pipeline():
    logger = setup_logger()
    all_data = []

    all_errors = []

    files = os.listdir(RAW_FOLDER)

    zip_files = [

        f for f in files

        if f.endswith(".zip")

    ]

    logger.info(f"Found {len(zip_files)} batches")

    for file in zip_files:

        path = os.path.join(

            RAW_FOLDER,
            file
        )

        logger.info(f"Processing {file}")

        df = extract_batch(path)

        if df.empty:

            logger("No data found")

            continue

        df = transform_data(df)

        errors = validate_data(df)

        all_data.append(df)

        all_errors.append(errors)

    if not all_data:

        logger("No data processed")

        return

    final_df = pd.concat(
        all_data,
        ignore_index=True
    )

    final_errors = pd.concat(
        all_errors,
        ignore_index=True
    )

    output_path = os.path.join(

        PROCESSED_FOLDER,
        "final_report.xlsx"
    )

    generate_excel_report(

        final_df,
        final_errors,
        output_path

    )
#Load to sql
    load_to_sql(

    final_df,
    final_errors

)


    logger.info(f"Total records processed: {len(final_df)}")

    logger.info(f"Total validation errors: {len(final_errors)}")
    logger.info("Pipeline complete")


if __name__ == "__main__":

    run_pipeline()