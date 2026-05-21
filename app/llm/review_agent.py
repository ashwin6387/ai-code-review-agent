from openai import OpenAI
import json
from app.config import OPENAI_API_KEY, MODEL_NAME
from app.llm.prompt_builder import build_review_prompt

client = OpenAI(api_key=OPENAI_API_KEY)


def review_code(code_chunk: str):

    prompt = build_review_prompt(code_chunk)

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You are an expert AI code reviewer"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content

    try:
        return json.loads(content)
    except Exception:
        return []