import pandas as pd


class Aggregator:

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def aggregate(self, x, y, operation="sum"):

        if operation == "sum":

            result = (
                self.df
                .groupby(x, as_index=False)[y]
                .sum()
            )

        elif operation == "mean":

            result = (
                self.df
                .groupby(x, as_index=False)[y]
                .mean()
            )

        elif operation == "count":

            result = (
                self.df
                .groupby(x, as_index=False)[y]
                .count()
            )

        elif operation == "max":

            result = (
                self.df
                .groupby(x, as_index=False)[y]
                .max()
            )

        elif operation == "min":

            result = (
                self.df
                .groupby(x, as_index=False)[y]
                .min()
            )

        else:

            result = (
                self.df
                .groupby(x, as_index=False)[y]
                .sum()
            )

        return result