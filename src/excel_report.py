import pandas as pd
import os

def generate_excel_report(clean_df,error_df,output_path):

    os.makedirs("data/processed",exist_ok=True)

    with pd.ExcelWriter(
        output_path,
        engine="xlsxwriter"
    ) as writer:

        clean_df.to_excel(
            writer,
            sheet_name="Cleaned Data",
            index=False
        )

        error_df.to_excel(
            writer,
            sheet_name="Validation Errors",
            index=False
        )

        summary = pd.DataFrame({

            "Metric":[
                "Total records",
                "Total errors",
                "Error rate"
            ],

            "Value":[
                len(clean_df),
                len(error_df),
                len(error_df)/len(clean_df)
            ]

        })

        summary.to_excel(
            writer,
            sheet_name="Data Quality Summary",
            index=False
        )

        workbook = writer.book

        header_format = workbook.add_format({

            "bold":True,
            "border":1,
            "bg_color":"#D9E1F2"

        })

        high_format = workbook.add_format({

            "bg_color":"#FFC7CE"

        })

        medium_format = workbook.add_format({

            "bg_color":"#FFEB9C"

        })

        for sheet in ["Cleaned Data","Validation Errors"]:

            worksheet = writer.sheets[sheet]

            columns = clean_df.columns if sheet=="Cleaned Data" else error_df.columns

            for col_num,value in enumerate(columns):

                worksheet.write(
                    0,
                    col_num,
                    value,
                    header_format
                )

                worksheet.set_column(
                    col_num,
                    col_num,
                    18
                )

            worksheet.freeze_panes(1,0)

            worksheet.autofilter(
                0,
                0,
                0,
                len(columns)-1
            )

        error_sheet = writer.sheets["Validation Errors"]

        severity_col = error_df.columns.get_loc("severity")

        error_sheet.conditional_format(

            1,
            severity_col,
            len(error_df),
            severity_col,

            {
                "type":"text",
                "criteria":"containing",
                "value":"HIGH",
                "format":high_format
            }

        )

        error_sheet.conditional_format(

            1,
            severity_col,
            len(error_df),
            severity_col,

            {
                "type":"text",
                "criteria":"containing",
                "value":"MEDIUM",
                "format":medium_format
            }

        )