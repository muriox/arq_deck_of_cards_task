from app.game_of_kings import GameOfKings
from deckofcardsapi.provider import DeckOfCardsApiAdapter
from utils.logging import TransactionLogger
from utils.reporting import PileReporter


def main():
    sdk_adapter = DeckOfCardsApiAdapter()
    logger = TransactionLogger()
    reporter = PileReporter()

    game = GameOfKings(sdk_adapter, logger, reporter)

    # game.play()
    result = game.play()

    logger.print_logs()     # Activity/Transactional logs
    reporter.print_report(result["piles"]) # Pile report

if __name__ == "__main__":
    main()