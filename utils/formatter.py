import pandas as pd


class Formatter:

    @staticmethod
    def value(value):

        if isinstance(value, float):
            return f"{value:,.2f}"

        if isinstance(value, int):
            return f"{value:,}"

        return str(value)

    @staticmethod
    def dataframe(df: pd.DataFrame):

        return df.round(2)