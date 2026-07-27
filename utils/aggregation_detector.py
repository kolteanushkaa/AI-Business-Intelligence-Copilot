class AggregationDetector:

    def __init__(self):

        self.operations = {
            "sum": [
                "sum",
                "total",
                "overall",
                "combined"
            ],
            "mean": [
                "average",
                "avg",
                "mean"
            ],
            "count": [
                "count",
                "number",
                "how many",
                "total number"
            ],
            "max": [
                "maximum",
                "max",
                "highest",
                "largest",
                "top",
                "best"
            ],
            "min": [
                "minimum",
                "min",
                "lowest",
                "smallest",
                "least",
                "worst"
            ]
        }

    def detect(self, question):

        question = question.lower()

        for operation, keywords in self.operations.items():

            if any(keyword in question for keyword in keywords):
                return operation

        return "sum"