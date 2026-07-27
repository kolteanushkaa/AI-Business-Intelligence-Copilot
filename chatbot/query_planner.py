import json

from chatbot.llm import ask_llm


class QueryPlanner:

    def __init__(self, df):

        self.df = df

    def plan(self, question):

        columns = ", ".join(self.df.columns.tolist())

        prompt = f"""
You are an AI Business Intelligence Query Planner.

Dataset Columns:
{columns}

User Question:
{question}

Your task is to convert the user's request into JSON.

Return ONLY valid JSON.

JSON Format:

{{
    "task": "analysis | chart | chat",
    "chart_type": "bar | line | pie | scatter | histogram | box | null",
    "x": "column name or null",
    "y": "column name or null",
    "aggregation": "sum | mean | count | max | min"
}}

Rules:

1. Return ONLY JSON.
2. Never explain.
3. Never use markdown.
4. If chart not requested:
   chart_type = null
5. If x or y not applicable:
   use null.
6. If aggregation not mentioned:
   use "sum".
"""

        try:

            response = ask_llm(prompt)

            response = response.strip()

            response = response.replace("```json", "")
            response = response.replace("```", "")
            response = response.strip()

            return json.loads(response)

        except Exception:

            return {
                "task": "chat",
                "chart_type": None,
                "x": None,
                "y": None,
                "aggregation": "sum"
            }