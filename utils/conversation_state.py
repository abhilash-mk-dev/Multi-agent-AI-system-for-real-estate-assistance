class ConversationState:
    def __init__(self):
        self.reset()

    def reset(self):
        self.state = {
            "area": None,
            "rent": None,
            "bathrooms": None,
            "BHK": None,
            "locality": None,
            "facing": None,
            "parking": None,
        }
        self.active_intent = None  # 👈 ADD THIS

    def update(self, new_values: dict):
        for key, value in new_values.items():
            if value is not None:
                self.state[key] = value

    def get_missing_fields(self, required_fields):
        return [
            field for field in required_fields
            if self.state.get(field) is None
        ]

    def as_features(self):
        return self.state.copy()

