import pandas as pd


REQUIRED_COLUMN = "close"


def load_dataset(input_path):
    try:
        df = pd.read_csv(input_path, sep=",")

        # Clean column names
        df.columns = df.columns.str.strip()

        if df.empty:
            raise ValueError("Input CSV file is empty")

        if REQUIRED_COLUMN not in df.columns:
            raise ValueError("Required column 'close' not found")

        return df

    except FileNotFoundError:
        raise FileNotFoundError(f"Input file not found: {input_path}")

    except pd.errors.EmptyDataError:
        raise ValueError("CSV file is empty")

    except pd.errors.ParserError:
        raise ValueError("Invalid CSV format")