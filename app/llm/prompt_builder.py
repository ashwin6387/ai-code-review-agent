def build_review_prompt(code_chunk: str):

    prompt = f"""
You are a senior software engineer.

Analyze the following code.

Detect:
- bugs
- security issues
- performance issues
- bad practices
- maintainability problems

Return ONLY valid JSON.

Schema:
[
  {{
    "line": int,
    "category": string,
    "severity": string,
    "confidence": int,
    "comment": string
  }}
]

Code:
{code_chunk}
"""

    return prompt