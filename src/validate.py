import pandas as pd

def validate_data(df: pd.DataFrame):

    errors = []

    def record_error(rows, reason, severity):

        for idx,row in rows.iterrows():

            errors.append({

                "document_id": row["document_id"],
                "batch_id": row["batch_id"],
                "source_file": row["source_file"],
                "error_reason": reason,
                "severity": severity

            })

    record_error(
        df[df["client_id"]=="UNKNOWN"],
        "Missing client_id",
        "HIGH"
    )

    record_error(
        df[df["total_amount"]<0],
        "Negative total",
        "HIGH"
    )

    record_error(
        df[df["issue_date"]>pd.Timestamp.today()],
        "Future date",
        "MEDIUM"
    )

    record_error(
        df[df["issue_date"].isna()],
        "Missing date",
        "MEDIUM"
    )

    valid_currency=["GBP","USD","EUR"]

    record_error(
        df[~df["currency"].isin(valid_currency)],
        "Invalid currency",
        "LOW"
    )

    error_df = pd.DataFrame(errors)

    return error_df