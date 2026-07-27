import pandas as pd


def build_prompt(df: pd.DataFrame, question: str) -> str:
    """
    Build a prompt containing dataset information
    and the user's question.
    """

    columns = ", ".join(df.columns)

    preview = df.head(50).to_string(index=False)

    prompt = f"""
You are analyzing the following business dataset.

Dataset Columns:
{columns}

Dataset Preview:
{preview}

User Question:
{question}

Answer the question using only the uploaded dataset.
If the answer cannot be determined, clearly say so.
"""

    return prompt