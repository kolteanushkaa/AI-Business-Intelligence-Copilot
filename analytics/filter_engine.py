import pandas as pd


class FilterEngine:

    def __init__(self, df: pd.DataFrame):

        self.df = df

    # ---------------------------------------
    # Filter by Exact Value
    # ---------------------------------------
    def filter_data(self, column, value):

        if column not in self.df.columns:
            return None

        filtered_df = self.df[
            self.df[column]
            .astype(str)
            .str.strip()
            .str.lower()
            ==
            str(value).strip().lower()
        ]

        return filtered_df

    # ---------------------------------------
    # Contains Filter
    # Example:
    # Product contains "Laptop"
    # ---------------------------------------
    def contains_filter(self, column, value):

        if column not in self.df.columns:
            return None

        filtered_df = self.df[
            self.df[column]
            .astype(str)
            .str.contains(
                str(value),
                case=False,
                na=False
            )
        ]

        return filtered_df

    # ---------------------------------------
    # Greater Than Filter
    # ---------------------------------------
    def greater_than(self, column, value):

        if column not in self.df.columns:
            return None

        try:

            filtered_df = self.df[
                self.df[column] > float(value)
            ]

            return filtered_df

        except Exception:

            return None

    # ---------------------------------------
    # Less Than Filter
    # ---------------------------------------
    def less_than(self, column, value):

        if column not in self.df.columns:
            return None

        try:

            filtered_df = self.df[
                self.df[column] < float(value)
            ]

            return filtered_df

        except Exception:

            return None

    # ---------------------------------------
    # Between Filter
    # ---------------------------------------
    def between(self, column, lower, upper):

        if column not in self.df.columns:
            return None

        try:

            filtered_df = self.df[
                self.df[column].between(
                    float(lower),
                    float(upper)
                )
            ]

            return filtered_df

        except Exception:

            return None

    # ---------------------------------------
    # Get Unique Values
    # ---------------------------------------
    def unique_values(self, column):

        if column not in self.df.columns:
            return []

        return sorted(
            self.df[column]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )