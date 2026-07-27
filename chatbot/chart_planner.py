class ChartPlanner:

    def detect_chart(self, question):

        question = question.lower()

        if "line" in question:
            return "line"

        if "pie" in question:
            return "pie"

        if "scatter" in question:
            return "scatter"

        if "histogram" in question:
            return "histogram"

        if "box" in question:
            return "box"

        return "bar"