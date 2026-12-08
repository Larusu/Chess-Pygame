# Chess-Pygame

A WIP chess game built with Python and [`pygame-ce`](https://pypi.org/project/pygame-ce/), using FEN Notation to track board and game state.

## Features (so far)

- Board rendering with coordinates, selection highlights, and legal move indicators
- Click-to-move and drag-and-drop piece controls
- Right-click square annotations
- Turn-based movement and captures for all pieces
- FEN state updates (piece placement, active color, castling rights, en passant, half-move/full-move counters)
- Special moves: en passant, castling, and preventing the king from moving into attacked squares

## Controls

- **Left-click / Drag & Drop**: Select and move pieces
- **Right-click**: Toggle square highlight annotations
- **Esc**: Quit the game

## How to Run

### Prerequisites

- Python 3.12+ (developed on Python 3.14)
- `pygame-ce`

### Setup

```bash
git clone https://github.com/Larusu/Chess-Pygame.git
cd chess_pygame
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install pygame-ce
```

### Run

Because the project uses package-relative imports, run it as a module from the **parent directory** of `chess_pygame`:

```bash
cd ..
python -m chess_pygame
```

## TODO

- [ ] Pawn promotion (logic + promotion piece picker UI)
- [ ] Check detection (pins, blocking/capturing checks, no castling through/out of check)
- [ ] Checkmate & stalemate detection
- [ ] Draw rules (50-move rule, threefold repetition, insufficient material)
- [ ] Move history & algebraic notation display
- [ ] UI improvements (turn indicator, game-over screen, restart option)
- [ ] Chess engine
- [ ] Sound effects
