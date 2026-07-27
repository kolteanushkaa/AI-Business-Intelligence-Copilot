from openai import OpenAI

from config.settings import (
    OPENAI_API_KEY,
    MODEL
)

from config.prompts import SYSTEM_PROMPT


client = OpenAI(
    api_key=OPENAI_API_KEY
)


def ask_llm(user_prompt):

    try:

        response = client.responses.create(

            model=MODEL,

            input=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ]
        )

        text = response.output_text.strip()

        # Remove markdown code blocks if present
        text = text.replace("```json", "")
        text = text.replace("```", "")
        text = text.strip()

        return text

    except Exception as e:

        return f"Error: {str(e)}"