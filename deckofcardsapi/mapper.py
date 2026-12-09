from domain.model import Card, Deck

class DeckOfCardsApiMapper:
    
    @staticmethod
    def to_card(payload):

        return Card(
            code=payload["code"],
            value=payload["value"],
            suit=payload["suit"]
        )

    # @staticmethod
    # def to_deck(payload):

    #     return Deck(
    #         deck_id=payload["deck_id"],
    #         shuffled=payload["shuffled"],
    #         remaining=payload["remaining"]
    #     )