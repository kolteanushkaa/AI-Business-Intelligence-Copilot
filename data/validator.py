import pandas as pd


class DataValidator:
    """
    Validates uploaded datasets before analysis.
    """

    ALLOWED_EXTENSIONS = [".csv", ".xlsx"]

    @staticmethod
    def validate_file(uploaded_file):

        if uploaded_file is None:
            return False, "No file uploaded."

        filename = uploaded_file.name.lower()

        if not any(filename.endswith(ext) for ext in DataValidator.ALLOWED_EXTENSIONS):
            return False, "Only CSV and Excel files are supported."

        return True, "Valid file."

    @staticmethod
    def validate_dataframe(df: pd.DataFrame):

        if df.empty:
            return False, "Dataset is empty."

        if df.shape[1] == 0:
            return False, "Dataset has no columns."

        return True, "Dataset looks good."