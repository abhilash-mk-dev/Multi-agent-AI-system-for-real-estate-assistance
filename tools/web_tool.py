def fetch_market_info(locality: str) -> dict:
    """
    Returns general real estate info for a Bengaluru locality.
    """

    return {
        "locality": locality,
        "avg_price_per_sqft": "₹7,500 – ₹9,000",
        "market_trend": "Upward trend due to IT demand",
        "rental_yield": "3–4%",
        "demand_drivers": [
            "IT hubs",
            "Metro connectivity",
            "New residential projects"
        ]
    }




