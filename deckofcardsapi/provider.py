import requests
from domain.interfaces import DeckProvider
from .mapper import DeckOfCardsApiMapper

class DeckOfCardsApiAdapter (DeckProvider):

    BASE_URL = (
        "https://deckofcardsapi.com/api/deck/"
    )
    NEW_SHUFFLE_STR = "/new/shuffle/"
    DRAW_COUNT_STR = "/draw/?count=1"
    PILE_PATH_STR = "/pile/"
    ADD_CARDS_STR = "/add/?cards="

    def create_shuffled_deck(self):
        response = requests.get(f"{self.BASE_URL}{self.NEW_SHUFFLE_STR}")
        
        response.raise_for_status()

        payload = response.json()

        # return payload["deck_id"]
        return payload

    def draw_card(self, deck_id: str):
        response = requests.get(f"{self.BASE_URL}{deck_id}{self.DRAW_COUNT_STR}")

        response.raise_for_status()

        payload = response.json()

        cards = payload["cards"]

        if not cards:
            return None

        # return DeckOfCardsApiMapper.to_card(cards[0])
        return cards


    def add_to_pile(self, deck_id, pile_name, card_code):
        response = requests.get(
            f"{self.BASE_URL}{deck_id}"
            f"{self.PILE_PATH_STR}{pile_name}"
            f"{self.ADD_CARDS_STR}{card_code}"
            )

        response.raise_for_status()

        return response.json()
    