import zipfile
import os
import pandas as pd

def extract_batch(zip_path: str) -> pd.DataFrame:

    batch_id = os.path.basename(zip_path).replace(".zip","")

    dfs = []

    try:

        with zipfile.ZipFile(zip_path,'r') as z:

            file_list = z.namelist()

            if not file_list:
                print(f"No files found in {zip_path}")
                return pd.DataFrame()

            for file in file_list:

                if file.endswith(".csv"):

                    try:

                        with z.open(file) as f:

                            df = pd.read_csv(f)

                            df["batch_id"] = batch_id
                            df["source_file"] = file

                            dfs.append(df)

                    except Exception as e:

                        print(f"Failed processing {file}: {e}")

        if dfs:

            combined_df = pd.concat(dfs,ignore_index=True)

            return combined_df

        return pd.DataFrame()

    except zipfile.BadZipFile:

        print(f"Bad zip file: {zip_path}")

        return pd.DataFrame()