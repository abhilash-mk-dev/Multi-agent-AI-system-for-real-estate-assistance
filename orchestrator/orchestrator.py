from agents.price_agent import price_prediction_agent
from agents.market_agent import market_info_agent
from agents.router_agent import router_agent
from agents.synthesizer_agent import synthesizer_agent
from utils.conversation_state import ConversationState

conversation_state = ConversationState()



def orchestrate(user_input: str) -> dict:
    routing_decision = router_agent(user_input)
    results = {}


    required_fields = ["area", "rent", "bathrooms", "BHK", "locality"]
    missing = conversation_state.get_missing_fields(required_fields)

    if missing and conversation_state.active_intent == "PRICE":
        routing_decision["agents"] = ["PRICE_AGENT"]

    for agent in routing_decision["agents"]:
        if agent == "PRICE_AGENT":
            conversation_state.active_intent = "PRICE"

            price_result = price_prediction_agent(
                user_input,
                conversation_state
            )

            if price_result["status"] == "needs_clarification":
                return {
                    "response_type": "clarification",
                    "message": (
                        "I still need the following details to estimate the price: "
                        + ", ".join(price_result["missing_fields"])
                    )
                }

            if price_result["status"] == "success":
                results["price"] = price_result

        elif agent == "MARKET_AGENT":
            results["market"] = market_info_agent(user_input)

    if not results:
        return {
            "response_type": "clarification",
            "message": "I need more information to proceed."
        }

    final_message = synthesizer_agent(results)

    return {
        "response_type": "final",
        "message": final_message
    }