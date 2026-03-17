import json
from utils.llm_client import call_llm
from utils.prompt_templates import enforce_json_output
from tools.web_tool import fetch_market_info
from utils.llm_client import extract_json_from_text


SYSTEM_PROMPT = enforce_json_output(
    instructions="""
You are a real estate market analysis agent for Bengaluru.

Your task:
- Understand the user's query about real estate trends
- Extract the locality the user is asking about
- Call the market information tool
- Return structured insights

Locality rules:
- Must be a valid Bengaluru locality
- Use Title Case (e.g., Whitefield, HSR Layout, Indiranagar)
- If locality is not explicitly mentioned, infer the most likely one from context

Do NOT provide pricing predictions.
Do NOT invent numerical values.
""",
    json_schema="""
{
  "locality": "",
  "intent": ""
}
"""
)

def market_info_agent(user_input: str) -> dict:
    llm_output = call_llm(
        system_prompt=SYSTEM_PROMPT,
        user_prompt=user_input
    )

    parsed = extract_json_from_text(llm_output)

    if parsed is None:
        raise ValueError("Market agent failed to produce valid JSON.")

    locality = parsed["locality"]
    intent = parsed["intent"]

    market_data = fetch_market_info(locality)

    return {
        "intent": intent,
        "market_info": market_data
    }

