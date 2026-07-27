class ChartHelper:

    @staticmethod
    def guess_columns(df):

        numeric = df.select_dtypes(include="number").columns

        categorical = df.select_dtypes(exclude="number").columns

        if len(categorical) == 0:
            return None, None

        if len(numeric) == 0:
            return None, None

        return categorical[0], numeric[0]