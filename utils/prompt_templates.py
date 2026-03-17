def enforce_json_output(instructions: str, json_schema: str) -> str:
    """
    Wraps instructions with strict JSON output enforcement.
    """

    return f"""
{instructions}

IMPORTANT:
- Return ONLY valid JSON
- Do NOT include explanations
- Do NOT include markdown
- Follow this JSON schema exactly:

{json_schema}
"""
