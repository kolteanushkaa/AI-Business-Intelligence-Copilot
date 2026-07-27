from analytics.business_engine import BusinessEngine
from chatbot.ai_planner import AIPlanner
from utils.column_matcher import ColumnMatcher


class QueryExecutor:

    def __init__(self, df):

        self.df = df
        self.engine = BusinessEngine(df)

    def execute(self, question):

        planner = AIPlanner(question)

        task = planner.detect_task()

        if task == "summary":

            return self.engine.summary()

        if task == "missing":

            return self.engine.missing_values()

        if task == "duplicates":

            return self.engine.duplicates()

        if task == "calculation":

            column = ColumnMatcher.find_column(
                self.df.columns,
                question,
            )

            if column is None:
                return None

            q = question.lower()

            if "average" in q or "mean" in q:
                return self.engine.average(column)

            if "maximum" in q or "highest" in q or "max" in q:
                return self.engine.maximum(column)

            if "minimum" in q or "lowest" in q or "min" in q:
                return self.engine.minimum(column)

            if "count" in q:
                return self.engine.count()

            return self.engine.total(column)

        return None