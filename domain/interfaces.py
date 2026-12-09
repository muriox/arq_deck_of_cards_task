from abc import ABC, abstractmethod
from .model import Card

class DeckProvider(ABC):

    @abstractmethod
    def create_shuffled_deck(self) -> str:
        pass

    @abstractmethod
    def draw_card(self, deck_id: str) -> Card | None:
        pass

    @abstractmethod
    def add_to_pile(self, deck_id: str, pile_name: str, card_code) -> None:
        pass

