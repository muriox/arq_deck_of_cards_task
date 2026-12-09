from dataclasses import dataclass, field
from typing import List


@dataclass(frozen=True)
class Card:
    code: str
    value: str
    suit: str

# @dataclass
# class Deck:
#     deck_id: str
#     remaining: int
    
@dataclass
class Pile:
    name: str
    cards: List[Card] = field(default_factory=list)

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    @property
    def top_card(self) -> Card | None:
        return self.cards[-1] if self.cards else None

    @property
    def bottom_card(self) -> Card | None:
        return self.cards[0] if self.cards else None
    