import pandas as pd

def transform_data(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    # Standardise column names
    df.columns = df.columns.str.lower().str.strip()

    # Convert dates
    df["issue_date"] = pd.to_datetime(
        df["issue_date"],
        errors="coerce"
    )

    # Convert numeric fields
    df["total_amount"] = pd.to_numeric(
        df["total_amount"],
        errors="coerce"
    )

    # Standardise text
    df["currency"] = (
        df["currency"]
        .str.upper()
        .str.strip()
    )

    df["document_type"] = (
        df["document_type"]
        .str.lower()
        .str.strip()
    )

    # Handle missing client ids
    df["client_id"] = df["client_id"].fillna("UNKNOWN")

    # Remove exact duplicates
    df = df.drop_duplicates()

    # Remove duplicate document ids (keep latest)
    df = df.sort_values("issue_date")

    df = df.drop_duplicates(
        subset=["document_id"],
        keep="last"
    )

    # Add processing timestamp
    df["processed_timestamp"] = pd.Timestamp.now()

    return df