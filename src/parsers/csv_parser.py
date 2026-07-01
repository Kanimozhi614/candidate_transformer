import pandas as pd


def parse_csv(file_path):

    try:

        df = pd.read_csv(file_path)

        return df.to_dict(
            orient="records"
        )

    except Exception as e:

        print(
            f"CSV Error: {e}"
        )

        return []