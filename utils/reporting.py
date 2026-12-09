class PileReporter:

    def print_report(self, piles):

        print()
        print("=" * 60)
        print("PILE REPORT")
        print("=" * 60)

        for pile in piles:
            print()
            print(f"Pile: {pile.name}")

            # Extract as a list of tuples
            extracted_data = [(card["code"], card["value"], card["suit"]) for card in pile.cards]
            print(f"Cards: {extracted_data}")

            # print(f"Cards: {len(pile.cards)}")
            # print(f"Cards: {len(pile["cards"])}")

            print(
                f"Top Card: "
                f"{pile.top_card["code"] + " - " + pile.top_card["value"]}"
            )

            print(
                f"Bottom Card: "
                f"{pile.bottom_card["code"] + " - " + pile.top_card["value"]}"
            )