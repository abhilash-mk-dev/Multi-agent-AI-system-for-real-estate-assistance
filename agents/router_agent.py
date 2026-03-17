import json
from utils.llm_client import call_llm, extract_json_from_text
from utils.prompt_templates import enforce_json_output


SYSTEM_PROMPT = enforce_json_output(
    instructions="""
You are an intent classification agent.

Available agents:
- PRICE_AGENT → for numerical price predictions or estimates
- MARKET_AGENT → for market trends, locality insights, or buying advice

Your ONLY task is to classify the user's query into one of the following:

1. PRICE_AGENT
2. MARKET_AGENT
3. BOTH

Rules:

- PRICE_AGENT → If the user asks about price, cost, estimation, rent, property details.
- MARKET_AGENT → If the user asks about trends, investment, growth, locality insights, demand, or general real estate conditions.
- BOTH → If the query requires both numerical price prediction and market analysis.

Do NOT explain your reasoning.
Return ONLY JSON.

Think carefully before deciding.
""",
    json_schema="""
{
  "agents": []
}
"""
)


def router_agent(user_input: str) -> dict:
    """
    LLM-based router with validation + retry.
    This is proper Level 2 orchestration.
    """

    # 🔹 First attempt
    llm_output = call_llm(
        system_prompt=SYSTEM_PROMPT,
        user_prompt=user_input
    )

    parsed = extract_json_from_text(llm_output)

    # 🔹 Retry once if invalid
    if parsed is None:
        retry_prompt = SYSTEM_PROMPT + """
IMPORTANT:
You MUST return ONLY valid JSON.
No explanation.
No extra text.
Only the JSON object.
"""

        llm_output = call_llm(
            system_prompt=retry_prompt,
            user_prompt=user_input
        )
        print("\n=== ROUTER RAW OUTPUT ===")
        print(llm_output)
        print("=== END OUTPUT ===\n")
        parsed = extract_json_from_text(llm_output)

    #  Hard fail only if both attempts failed
    if parsed is None:
        raise ValueError("Router failed to produce valid JSON.")

    #  Safety validation
    if "agents" not in parsed or not isinstance(parsed["agents"], list):
        raise ValueError("Router returned invalid structure.")

    return parsed