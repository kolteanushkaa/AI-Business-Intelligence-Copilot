from analytics.query_executor import QueryExecutor
from analytics.chart_engine import ChartEngine
from analytics.filter_engine import FilterEngine
from analytics.top_bottom_engine import TopBottomEngine
from analytics.correlation_engine import CorrelationEngine
from analytics.insight_engine import InsightEngine
from analytics.forecast_engine import ForecastEngine
from chatbot.ai_planner import AIPlanner
from chatbot.chart_planner import ChartPlanner
from chatbot.query_planner import QueryPlanner
from chatbot.llm import ask_llm
from chatbot.memory import add_message

from utils.column_detector import ColumnDetector
from utils.aggregation_detector import AggregationDetector

from config.prompts import build_explanation_prompt


class AIOrchestrator:

    def __init__(self, df):

        self.df = df

        self.executor = QueryExecutor(df)
        self.chart_engine = ChartEngine(df)
        self.filter_engine = FilterEngine(df)
        self.top_bottom_engine = TopBottomEngine(df)
        self.correlation_engine = CorrelationEngine(df)
        self.insight_engine = InsightEngine(df)
        self.forecast_engine = ForecastEngine(df)

        self.column_detector = ColumnDetector(df)
        self.aggregation_detector = AggregationDetector()

        self.query_planner = QueryPlanner(df)

    def process(self, question):

        add_message("user", question)

        planner = AIPlanner(question)
        task = planner.detect_task()

        plan = self.query_planner.plan(question)

        # ====================================================
        # FILTER
        # ====================================================
        if task == "filter":

            column = None
            value = None

            for col in self.df.columns:

                if col.lower() in question.lower():
                    column = col
                    break

            if column:

                parts = question.lower().split("where")

                if len(parts) > 1:

                    condition = parts[1]

                    if "=" in condition:
                        value = condition.split("=")[1].strip()

                    elif " is " in condition:
                        value = condition.split("is")[1].strip()

            if column and value:

                result = self.filter_engine.filter_data(
                    column,
                    value
                )

                if result is not None:

                    explanation = (
                        f"Found {len(result)} matching records."
                    )

                    add_message(
                        "assistant",
                        explanation
                    )

                    return {
                        "type": "analysis",
                        "result": result,
                        "explanation": explanation
                    }

            return {
                "type": "text",
                "data": "Unable to apply the requested filter."
            }

        # ====================================================
        # TOP / BOTTOM
        # ====================================================
        if task == "top_bottom":

            numeric_columns = self.df.select_dtypes(
                include="number"
            ).columns.tolist()

            if not numeric_columns:

                answer = "No numeric columns found."

                add_message(
                    "assistant",
                    answer
                )

                return {
                    "type": "text",
                    "data": answer
                }

            column = None

            detected = self.column_detector.detect(question)

            for c in detected:

                if c in numeric_columns:
                    column = c
                    break

            if column is None:
                column = numeric_columns[0]

            n = 10

            words = question.lower().split()

            for word in words:

                if word.isdigit():
                    n = int(word)
                    break

            if any(
                word in question.lower()
                for word in [
                    "bottom",
                    "lowest",
                    "worst"
                ]
            ):

                result = self.top_bottom_engine.bottom_n(
                    column,
                    n
                )

                title = f"Bottom {n} records by {column}"

            else:

                result = self.top_bottom_engine.top_n(
                    column,
                    n
                )

                title = f"Top {n} records by {column}"

            explanation = ask_llm(
                f"""
Analyze this business result.

{title}

Give:

1. Summary

2. Business Insight

3. Recommendation
"""
            )

            add_message(
                "assistant",
                explanation
            )

            return {
                "type": "analysis",
                "result": result,
                "explanation": explanation
            }

        # ====================================================
        # CHART
        # ====================================================
        if task == "chart":

            chart_planner = ChartPlanner()

            chart_type = plan.get("chart_type")

            if not chart_type:
                chart_type = chart_planner.detect_chart(question)

            x = plan.get("x")
            y = plan.get("y")

            numeric = self.df.select_dtypes(
                include="number"
            ).columns.tolist()

            categorical = self.df.select_dtypes(
                exclude="number"
            ).columns.tolist()

            if x not in self.df.columns:
                x = None

            if y not in self.df.columns:
                y = None

            if x is None or y is None:

                detected = self.column_detector.detect(
                    question
                )

                for col in detected:

                    if col in categorical and x is None:
                        x = col

                    if col in numeric and y is None:
                        y = col

            if x is None and categorical:
                x = categorical[0]

            if y is None and numeric:
                y = numeric[0]

            if x is None or y is None:

                return {
                    "type": "text",
                    "data": "Unable to determine chart columns."
                }

            operation = plan.get("aggregation")

            if not operation:
                operation = self.aggregation_detector.detect(
                    question
                )

            if chart_type == "line":

                fig = self.chart_engine.line_chart(
                    x,
                    y,
                    operation
                )

            elif chart_type == "pie":

                fig = self.chart_engine.pie_chart(
                    x,
                    y,
                    operation
                )

            elif chart_type == "scatter":

                fig = self.chart_engine.scatter_chart(
                    x,
                    y
                )

            elif chart_type == "histogram":

                fig = self.chart_engine.histogram(
                    y
                )

            elif chart_type == "box":

                fig = self.chart_engine.box_plot(
                    y
                )

            else:

                fig = self.chart_engine.bar_chart(
                    x,
                    y,
                    operation
                )

            explanation = ask_llm(
                f"""
Explain this chart.

Chart Type: {chart_type}
X: {x}
Y: {y}
Aggregation: {operation}

Provide:

1. Summary

2. Business Insight

3. Recommendation
"""
            )

            add_message(
                "assistant",
                explanation
            )

            return {
                "type": "chart",
                "figure": fig,
                "explanation": explanation
            }

        # ====================================================
        # CHAT
        # ====================================================
        if task == "chat":

            answer = ask_llm(question)

            add_message(
                "assistant",
                answer
            )

            return {
                "type": "text",
                "data": answer
            }

        # ====================================================
        # ANALYSIS
        # ====================================================
        result = self.executor.execute(question)

        if result is None:

            answer = (
                "I couldn't identify the requested operation."
            )

            add_message(
                "assistant",
                answer
            )

            return {
                "type": "text",
                "data": answer
            }

        explanation = ask_llm(
            build_explanation_prompt(
                question,
                result
            )
        )

        add_message(
            "assistant",
            explanation
        )

        return {
            "type": "analysis",
            "result": result,
            "explanation": explanation
        }
        
        if task == "correlation":
            fig = self.correlation_engine.matrix()
            return {
                "type": "chart",
                "figure": fig,
                "explanation": "Correlation matrix generated successfully."
                }
        if task == "insight":
            result = self.insight_engine.generate()
            return {
            "type": "text",
            "data": result
                }
        if task == "forecast":
            numeric = self.df.select_dtypes(
                include="number"
                ).columns.tolist()
            if not numeric:
                return {
            "type": "text",
            "data": "No numeric columns found."
        }
                column = numeric[0]
                detected = self.column_detector.detect(question)
                for c in detected:
                    if c in numeric:
                        column = c
                        break
                fig = self.forecast_engine.forecast(column)
                return {
                    "type": "chart",
                    "figure": fig,
                    "explanation": f"Forecast generated for {column}."
                }