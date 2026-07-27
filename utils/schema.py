import pandas as pd


class DatasetSchema:

    def __init__(self, df: pd.DataFrame):

        self.df = df

    def numeric_columns(self):

        return self.df.select_dtypes(
            include="number"
        ).columns.tolist()

    def categorical_columns(self):

        return self.df.select_dtypes(
            exclude="number"
        ).columns.tolist()

    def all_columns(self):

        return self.df.columns.tolist()