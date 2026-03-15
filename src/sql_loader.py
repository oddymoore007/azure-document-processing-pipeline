from sqlalchemy import create_engine
import pandas as pd


def load_to_sql(clean_df,error_df):

    engine = create_engine(

        "sqlite:///data/processed/pipeline.db"

    )

    clean_df.to_sql(

        "documents",

        engine,

        if_exists="replace",

        index=False

    )

    error_df.to_sql(

        "validation_errors",

        engine,

        if_exists="replace",

        index=False

    )

    print("Data loaded to SQL")