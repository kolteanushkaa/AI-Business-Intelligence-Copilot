import difflib


class ColumnMatcher:

    @staticmethod
    def find_column(columns, question):

        columns_lower = [c.lower() for c in columns]

        for column in columns:

            if column.lower() in question.lower():
                return column

        words = question.lower().split()

        matches = difflib.get_close_matches(
            " ".join(words),
            columns_lower,
            n=1,
            cutoff=0.5,
        )

        if matches:

            index = columns_lower.index(matches[0])

            return columns[index]

        return None