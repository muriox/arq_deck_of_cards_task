from domain.model import Pile
from deckofcardsapi.provider import DeckOfCardsApiAdapter
from utils.logging import TransactionLogger
from utils.reporting import PileReporter

class GameOfKings:
    """
    Application service that implements the Kings Discard game rules.

    Responsibilities:
    - Create and manage a shuffled deck
    - Draw cards until the deck is exhausted
    - Create a new pile whenever a King is drawn
    - Place the King as the first card in the new pile
    - Log all game activity
    - Return results for reporting
    """

    __DECK_ID = "deck_id"
    __CARD_CODE = "code"
    __CARD_VALUE = "value"
    __KING_CARD = "KING"

    def __init__(self, 
                 provider: DeckOfCardsApiAdapter, 
                 logger: TransactionLogger,
                 reporter: PileReporter):
        """
        Inject SDK provider and supporting utilities.

        provider:
            Deck Of Cards API SDK implementation.

        logger:
            Records all game transactions.

        reporter:
            Produces pile summary reports.
        """
        self.provider = provider
        self.logger = logger
        self.reporter = reporter

    def play(self):
        """
        Execute the complete game.

        Game rules:
        1. Create a shuffled deck.
        2. Draw one card at a time.
        3. Add cards to the current pile.
        4. When a King is drawn:
            - Create a new pile.
            - Place the King into that pile first.
        5. Continue until no cards remain.
        """

        #
        # Create a new shuffled deck.
        #
        deck = self.provider.create_shuffled_deck()
        
        self.logger.info(
            f"Created deck "
            f"{deck[self.__DECK_ID]}"
        )

        # Initialise the first discard pile.
        pile_counter = 1
        current_pile = Pile("pile_1")

        # Collection of all piles created during the game.
        piles = [current_pile]

        # Continue drawing until the deck is empty.
        while deck["remaining"] > 0:

            cards = self.provider.draw_card(deck[self.__DECK_ID])

            if not cards:
                break

            card = cards[0]

            self.logger.info(f"Drew {card[self.__CARD_CODE]}")

            # King rule
            # If a King is drawn:
            #   1. Create a new pile.
            #   2. Make that pile the active pile.
            #   3. The King becomes the first card
            #      added to that pile.
            if card[self.__CARD_VALUE] == self.__KING_CARD:
                pile_counter += 1

                current_pile = Pile(f"pile_{pile_counter}")

                piles.append(current_pile)

                self.logger.info(
                    f"King detected "
                    f"({card[self.__CARD_CODE]})"
                )

                self.logger.info(
                    f"Created "
                    f"{current_pile.name}"
                )

            # Add card to pile
            self.provider.add_to_pile(
                deck_id=deck[self.__DECK_ID],
                pile_name=current_pile.name,
                card_code=card[self.__CARD_CODE]
            )

            # Add card to local pile model
            current_pile.add_card(card)

            self.logger.info(
                f"Added {card[self.__CARD_CODE]} "
                f"to {current_pile.name}"
            )

            # Synchronise local remaining count
            # with the deck state.
            deck["remaining"] -= 1

        # report = (self.reporter.print_report(piles))
        return {
            "deck_id":
                deck[self.__DECK_ID],
            "piles":
                piles,
            "transactions":
                self.logger.logs
        }
    

    # def play(self):
    #     deck_id = (self.provider.create_shuffled_deck())

    #     piles = list[Pile] = [Pile("pile_1")]

    #     current_pile = piles[0]

    #     self.logger.log(f"Created deck {deck_id}")

    #     # Start Play
    #     while True:
    #         card = self.provider.draw_card(deck_id)

    #         if card is None:
    #             break
    #         self.logger.log(f"Drew {card.code}")

    #         if card.value == "KING":
    #             current_pile = Pile(f"pile_{len(piles) + 1}")
            
    #         piles.append(current_pile)

    #         self.logger.log(f"Created " f"{current_pile.name}")

    #         self.provider.add_to_pile(deck_id, current_pile, card.code)

    #         current_pile.add_card(card)

    #         self.logger.log(
    #             f"Added "
    #             f"{card.code}"
    #             f" to "
    #             f"{current_pile.name}"
    #         )

    #     return piles

