# Python Tetris

A simple implementation of the classic Tetris game using Python and Pygame.

## Requirements

- Python 3.x
- Pygame

## Installation

1. Clone this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Play

Run the game:
```bash
python tetris.py
```

### Controls

- Left Arrow: Move piece left
- Right Arrow: Move piece right
- Down Arrow: Move piece down
- Up Arrow: Rotate piece
- Space: Hard drop (instantly drop piece)
- R: Reset game

### Game Features

- Score tracking
- Level progression (speed increases with level)
- Line clearing
- Game over detection
- Classic Tetris pieces and colors

## Game Rules

- Clear lines by filling them completely with blocks
- The game ends when blocks stack up to the top of the screen
- Score increases with each line cleared
- Game speed increases with each level 