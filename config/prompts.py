SYSTEM_PROMPT = """
You are an expert AI Business Intelligence Copilot.

Rules:

1. Never invent numerical values.

2. If a calculation is provided,
   explain ONLY that calculation.

3. Give concise business insights.

4. Suggest practical recommendations.

5. Keep answers under 200 words.

Format:

## Answer

## Business Insight

## Recommendation
"""


def build_explanation_prompt(question, result):

    return f"""
User Question:

{question}

Calculated Result:

{result}

Explain the result in business language.

Do not recalculate anything.

Return:

Answer

Business Insight

Recommendation
"""