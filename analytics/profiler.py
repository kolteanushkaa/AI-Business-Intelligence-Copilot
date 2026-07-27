import pandas as pd


class DataProfiler:

    def __init__(self, df: pd.DataFrame):
        self.df = df

    def generate_profile(self):

        profile = {
            "rows": self.df.shape[0],
            "columns": self.df.shape[1],
            "missing": int(self.df.isnull().sum().sum()),
            "duplicates": int(self.df.duplicated().sum()),
            "numeric_columns": self.df.select_dtypes(include="number").columns.tolist(),
            "categorical_columns": self.df.select_dtypes(exclude="number").columns.tolist(),
            "memory_usage": round(
                self.df.memory_usage(deep=True).sum() / 1024**2,
                2
            ),
            "column_types": self.df.dtypes.astype(str).to_dict()
        }

        return profile