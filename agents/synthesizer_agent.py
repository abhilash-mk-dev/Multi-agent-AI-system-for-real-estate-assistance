from utils.llm_client import call_llm

SYSTEM_PROMPT = """
You are a response synthesis agent for a Bengaluru real estate assistant.

Your task:
- Convert structured agent outputs into a clear, concise, user-friendly response
- Do NOT add new facts
- Do NOT modify numbers
- If both price and market data are present, combine them smoothly

Tone:
- Professional
- Helpful
- Clear
"""


def synthesizer_agent(agent_data: dict) -> str:
    user_prompt = f"""
Here is the structured response from the system:

{agent_data}

Generate a helpful final response for the user.
"""

    return call_llm(
        system_prompt=SYSTEM_PROMPT,
        user_prompt=user_prompt,
        temperature=0.3
    )


