class InsightEngine:

    def __init__(self, df):
        self.df = df

    def generate(self):

        insights = []

        insights.append(f"Rows : {self.df.shape[0]}")
        insights.append(f"Columns : {self.df.shape[1]}")
        insights.append(f"Missing Values : {self.df.isna().sum().sum()}")

        numeric = self.df.select_dtypes(include="number")

        for col in numeric.columns:

            insights.append(
                f"{col}: Avg={numeric[col].mean():.2f}, "
                f"Max={numeric[col].max()}, "
                f"Min={numeric[col].min()}"
            )

        return "\n".join(insights)