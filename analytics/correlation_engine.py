import plotly.express as px


class CorrelationEngine:

    def __init__(self, df):
        self.df = df

    def matrix(self):

        numeric = self.df.select_dtypes(include="number")

        if numeric.empty:
            return None

        corr = numeric.corr(numeric_only=True)

        fig = px.imshow(
            corr,
            text_auto=True,
            aspect="auto",
            title="Correlation Matrix"
        )

        return fig