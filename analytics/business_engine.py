import pandas as pd


class BusinessEngine:

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def get_numeric_columns(self):
        return self.df.select_dtypes(include="number").columns.tolist()

    def get_categorical_columns(self):
        return self.df.select_dtypes(exclude="number").columns.tolist()

    def total(self, column):
        return self.df[column].sum()

    def average(self, column):
        return self.df[column].mean()

    def maximum(self, column):
        return self.df[column].max()

    def minimum(self, column):
        return self.df[column].min()

    def count(self):
        return len(self.df)

    def missing_values(self):
        return self.df.isnull().sum()

    def duplicates(self):
        return self.df.duplicated().sum()

    def top_values(self, column, n=10):
        return self.df[column].value_counts().head(n)

    def group_sum(self, group_column, value_column):

        return (
            self.df.groupby(group_column)[value_column]
            .sum()
            .sort_values(ascending=False)
        )

    def summary(self):

        return self.df.describe(include="all")