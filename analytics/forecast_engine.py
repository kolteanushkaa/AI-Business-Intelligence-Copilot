import numpy as np
import plotly.express as px
from sklearn.linear_model import LinearRegression


class ForecastEngine:

    def __init__(self, df):

        self.df = df

    def forecast(self, column, future=10):

        if column not in self.df.columns:
            return None

        y = self.df[column].dropna().values

        if len(y) < 2:
            return None

        X = np.arange(len(y)).reshape(-1, 1)

        model = LinearRegression()
        model.fit(X, y)

        future_x = np.arange(
            len(y) + future
        ).reshape(-1, 1)

        prediction = model.predict(future_x)

        fig = px.line(
            y=prediction,
            title=f"Forecast - {column}"
        )

        return fig