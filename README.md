# 2048 Game

A clean implementation of the classic 2048 game using Python and Pygame.

![2048 Game Screenshot](https://raw.githubusercontent.com/gabrielecirulli/2048/master/screenshot.png)

## How to Play

- Use **arrow keys** to move tiles in four directions.
- When two tiles with the same number touch, they **merge into one**!
- The goal is to create a tile with the number **2048**.
- After reaching 2048, you can keep playing to get a higher score.

## Requirements

- Python 3.7+
- Pygame 2.0+

## Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/game2048.git
cd game2048

# Install dependencies
pip install pygame
```

## Run

```bash
python game2048.py
```

## Controls

| Key | Action |
|-----|--------|
| ← → ↑ ↓ | Move tiles |
| Close window | Quit game |
| New Game button | Reset the game |

## Features

- Smooth graphical interface with rounded tiles
- Score tracking with best score persistence within session
- Win detection (reach 2048) with option to keep playing
- Game over detection when no moves are left
- Color-coded tiles matching the original 2048 design

## License

MIT License
