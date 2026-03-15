import pandas as pd
import random
import os
from datetime import datetime, timedelta

clients = ["C001","C002","C003","C004","C005"]

currencies = ["GBP","USD","EUR"]

def generate_invoice(batch_folder, invoice_num):

    data = []

    for i in range(10):

        document_id = f"INV-{invoice_num}-{i}"

        client_id = random.choice(clients)

        issue_date = datetime.today() - timedelta(days=random.randint(1,400))

        total_amount = random.randint(100,5000)

        currency = random.choice(currencies)

        document_type = "invoice"

        data.append([
            document_id,
            client_id,
            issue_date.date(),
            total_amount,
            currency,
            document_type
        ])

    df = pd.DataFrame(
        data,
        columns=[
            "document_id",
            "client_id",
            "issue_date",
            "total_amount",
            "currency",
            "document_type"
        ]
    )

    # Introduce problems intentionally

    df.loc[2,"client_id"] = None

    df.loc[4,"total_amount"] = -500

    df.loc[6,"issue_date"] = datetime.today() + timedelta(days=30)

    df.loc[8,"document_id"] = df.loc[1,"document_id"]

    file_path = f"{batch_folder}/invoice_{invoice_num}.csv"

    df.to_csv(file_path,index=False)


def generate_batch(batch_name):

    batch_folder = f"data/raw/{batch_name}"

    os.makedirs(batch_folder,exist_ok=True)

    for i in range(5):

        generate_invoice(batch_folder,i)


generate_batch("temp_batch_001")

generate_batch("temp_batch_002")

generate_batch("temp_batch_003")

print("Sample data generated")