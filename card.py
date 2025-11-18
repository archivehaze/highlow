class Card:
    NAME_MAP = {1: "ace", 11: "jack", 12: "queen", 13: "king"}

    def __init__(self, value, suit, image=None):
        # value MUST be an int 1..13
        self.value = int(value)
        self.suit = suit
        self.image = image

    @property
    def name(self):
        return Card.NAME_MAP.get(self.value, str(self.value))

    def __str__(self):
        return f"{self.name} of {self.suit}"

    def __repr__(self):
        return str(self)