# Card Game - Game of Kings

A simple SDK wrapper around the Deck of Cards API and an application that implements the Kings Discard Game.

## Structure

```text
arq_deck_of_cards_task/
│
├── domain/
│   ├── models.py
│   └── interfaces.py
│
├── deckofcardsapi/
│   ├── adapter.py
│   └── mapper.py
│
├── app/
│   └── game_of_kings.py
│
├── utils/
│   ├── logging.py
│   └── reporting.py
│
└── run.py
```

## Features

### SDK
- Create deck
- Create shuffled deck
- Draw cards
- Add cards to piles
- List pile contents
- Reshuffle deck

### Application
- Draw cards one at a time
- Create a new pile when a King is drawn
- Place the King as the first card in the new pile
- Log all transactions
- Report top card, bottom card, and card count for each pile

## Installation

```bash
pip install requests
```

## Run

```bash
python run.py
```
