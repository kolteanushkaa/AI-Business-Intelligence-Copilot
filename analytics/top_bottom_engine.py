import pandas as pd


class TopBottomEngine:

    def __init__(self, df: pd.DataFrame):

        self.df = df

    # ---------------------------------------
    # Top N Records
    # ---------------------------------------
    def top_n(self, column, n=10):

        if column not in self.df.columns:
            return None

        try:

            return (
                self.df
                .sort_values(
                    by=column,
                    ascending=False
                )
                .head(n)
            )

        except Exception:

            return None

    # ---------------------------------------
    # Bottom N Records
    # ---------------------------------------
    def bottom_n(self, column, n=10):

        if column not in self.df.columns:
            return None

        try:

            return (
                self.df
                .sort_values(
                    by=column,
                    ascending=True
                )
                .head(n)
            )

        except Exception:

            return None

    # ---------------------------------------
    # Top Categories by Aggregation
    # ---------------------------------------
    def top_group(self,
                  category_column,
                  value_column,
                  operation="sum",
                  n=10):

        if (
            category_column not in self.df.columns or
            value_column not in self.df.columns
        ):
            return None

        grouped = (
            self.df
            .groupby(category_column)[value_column]
        )

        if operation == "mean":

            result = grouped.mean()

        elif operation == "count":

            result = grouped.count()

        elif operation == "max":

            result = grouped.max()

        elif operation == "min":

            result = grouped.min()

        else:

            result = grouped.sum()

        return (
            result
            .sort_values(
                ascending=False
            )
            .head(n)
            .reset_index()
        )

    # ---------------------------------------
    # Bottom Categories by Aggregation
    # ---------------------------------------
    def bottom_group(self,
                     category_column,
                     value_column,
                     operation="sum",
                     n=10):

        if (
            category_column not in self.df.columns or
            value_column not in self.df.columns
        ):
            return None

        grouped = (
            self.df
            .groupby(category_column)[value_column]
        )

        if operation == "mean":

            result = grouped.mean()

        elif operation == "count":

            result = grouped.count()

        elif operation == "max":

            result = grouped.max()

        elif operation == "min":

            result = grouped.min()

        else:

            result = grouped.sum()

        return (
            result
            .sort_values(
                ascending=True
            )
            .head(n)
            .reset_index()
        )
        