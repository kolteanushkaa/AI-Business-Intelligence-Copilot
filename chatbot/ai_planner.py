import re


class AIPlanner:

    def __init__(self, question):

        self.question = question.lower()

    def detect_task(self):

        # ---------------------------------
        # Chart Detection
        # ---------------------------------
        if re.search(
            r"\b(chart|graph|plot|visual|bar|line|pie|scatter|histogram|box)\b",
            self.question
        ):
            return "chart"

        # ---------------------------------
        # Filter Detection
        # ---------------------------------
        if (
            "where" in self.question or
            "filter" in self.question or
            "only show" in self.question or
            "show data where" in self.question or
            "records where" in self.question
        ):
            return "filter"

        # ---------------------------------
        # Top / Bottom Detection
        # ---------------------------------
        if re.search(
            r"\b(top|bottom|highest|lowest|best|worst)\b",
            self.question
        ):
            return "top_bottom"
        
        if "correlation" in self.question:
            return "correlation"
        if "forecast" in self.question:
            return "forecast"
        if "insight" in self.question:
            return "insight"

        # ---------------------------------
        # Analysis Detection
        # ---------------------------------
        if re.search(
            r"\b(total|sum|average|avg|mean|count|max|maximum|min|minimum|summary|missing|duplicate)\b",
            self.question
        ):
            return "analysis"

        # ---------------------------------
        # Default
        # ---------------------------------
        return "chat"