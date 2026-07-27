import pandas as pd
import plotly.express as px

from analytics.aggregator import Aggregator


class ChartEngine:

    def __init__(self, df: pd.DataFrame):

        self.df = df
        self.aggregator = Aggregator(df)

    # ---------------------------------------
    # Bar Chart
    # ---------------------------------------
    def bar_chart(self, x, y, operation="sum"):

        chart_df = self.aggregator.aggregate(
            x,
            y,
            operation
        )

        fig = px.bar(
            chart_df,
            x=x,
            y=y,
            color=x,
            title=f"{operation.title()} of {y} by {x}"
        )

        fig.update_layout(
            template="plotly_white",
            height=500
        )

        return fig

    # ---------------------------------------
    # Line Chart
    # ---------------------------------------
    def line_chart(self, x, y, operation="sum"):

        chart_df = self.aggregator.aggregate(
            x,
            y,
            operation
        )

        fig = px.line(
            chart_df,
            x=x,
            y=y,
            markers=True,
            title=f"{operation.title()} of {y} by {x}"
        )

        fig.update_layout(
            template="plotly_white",
            height=500
        )

        return fig

    # ---------------------------------------
    # Pie Chart
    # ---------------------------------------
    def pie_chart(self, names, values, operation="sum"):

        chart_df = self.aggregator.aggregate(
            names,
            values,
            operation
        )

        fig = px.pie(
            chart_df,
            names=names,
            values=values,
            hole=0.4,
            title=f"{operation.title()} of {values}"
        )

        fig.update_layout(
            template="plotly_white",
            height=500
        )

        return fig

    # ---------------------------------------
    # Scatter Plot
    # ---------------------------------------
    def scatter_chart(self, x, y):

        fig = px.scatter(
            self.df,
            x=x,
            y=y,
            color=x,
            title=f"{y} vs {x}"
        )

        fig.update_layout(
            template="plotly_white",
            height=500
        )

        return fig

    # ---------------------------------------
    # Histogram
    # ---------------------------------------
    def histogram(self, column):

        fig = px.histogram(
            self.df,
            x=column,
            title=f"{column} Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            height=500
        )

        return fig

    # ---------------------------------------
    # Box Plot
    # ---------------------------------------
    def box_plot(self, column):

        fig = px.box(
            self.df,
            y=column,
            title=f"{column} Distribution"
        )

        fig.update_layout(
            template="plotly_white",
            height=500
        )

        return fig