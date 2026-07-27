import difflib

from utils.schema import DatasetSchema


class ColumnDetector:

    def __init__(self, df):

        self.schema = DatasetSchema(df)

    def detect(self, question):

        question = question.lower()

        columns = self.schema.all_columns()

        detected = []

        for column in columns:

            if column.lower() in question:

                detected.append(column)

        if detected:

            return detected

        words = question.split()

        for word in words:

            matches = difflib.get_close_matches(
                word,
                [c.lower() for c in columns],
                n=1,
                cutoff=0.6
            )

            if matches:

                detected.append(matches[0])

        result = []

        for item in detected:

            for column in columns:

                if column.lower() == item:

                    result.append(column)

        return list(dict.fromkeys(result))