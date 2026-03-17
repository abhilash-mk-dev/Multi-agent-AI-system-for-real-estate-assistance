import json
from utils.llm_client import call_llm
from utils.prompt_templates import enforce_json_output
from tools.regression_tool import predict_price
from utils.llm_client import extract_json_from_text


SYSTEM_PROMPT = enforce_json_output(
    instructions="""
You are a real estate price prediction agent for Bengaluru.

Your task:
- Extract structured features from the user input
- Extract ONLY the information explicitly mentioned by the user
- If a field is not mentioned, set it to null
- STRICTLY follow the allowed categorical values
- Return ONLY valid JSON

Required numerical fields (set to null if missing):
- area (int, in sqft)
- rent (int, monthly rent in INR)
- BHK (int)
- bathrooms (int)

Required categorical fields and constraints (set to null if missing):

1. locality (str)
- Must be a valid Bengaluru locality name
- Examples include:
  Whitefield, Electronic City, Marathahalli, Yelahanka,
  HSR Layout, BTM Layout, Indiranagar, Rajajinagar,
  Bannerghatta Road, Hebbal
- Preserve capitalization (Title Case)

2. facing (str)
- Must be one of:
  ["East", "West", "North", "South",
   "North-East", "North-West",
   "South-East", "South-West"]

3. parking (str)
- Must be one of:
  ["Bike", "Car", "Bike and Car", "None"]

Rules:
- Do NOT invent or guess missing values
- Do NOT infer numerical values
- Preserve capitalization exactly as listed
- Extract values only if the user explicitly mentions them
""",
    json_schema="""
{
  "area": null,
  "rent": null,
  "locality": null,
  "BHK": null,
  "facing": null,
  "bathrooms": null,
  "parking": null
}
"""
)


def price_prediction_agent(user_input: str, memory_state) -> dict:
    llm_output = call_llm(
        system_prompt=SYSTEM_PROMPT,
        user_prompt=user_input
    )

    extracted = extract_json_from_text(llm_output)

    # Update memory
    memory_state.update(extracted)

    required_fields = ["area", "rent", "bathrooms", "BHK", "locality"]
    missing = memory_state.get_missing_fields(required_fields)

    # If still missing → clarification
    if missing:
        return {
            "status": "needs_clarification",
            "missing_fields": missing
        }

    # All info present → RUN MODEL
    features = memory_state.as_features()
    prediction = predict_price(features)

    return {
        "status": "success",
        "input_features": features,
        "model_output": prediction
    }


