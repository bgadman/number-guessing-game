# Number Guessing Game
A graphical number guessing game developed using Python and Pygame, featuring progressive difficulty levels, unlockable content, achievements, and persistent player statistics.

## Features
- 5 predefined difficulty levels
- Custom Mode with configurable number ranges and attempt limits
- Interactive graphical user interface
- Visual indicators for remaining attempts
- Difficulty-based win streak tracking
- Unlockable achievements
- Secret menu with exclusive content
- Persistent statistics using JSON
- Background music and sound effects
- Custom animated studio introduction
- Music toggle and keyboard shortcuts

## Difficulty Levels

| Difficulty | Number Range | Attempts |
|:----------:|:------------:|:--------:|
| Easy       | 1–10         | 3        |
| Medium     | 1–50         | 5        |
| Hard       | 1–100        | 7        |
| Extreme    | 1–1,000      | 10       |
| Impossible | 1–1,000,000  | 15       |
| Custom     | Configurable | 1–15     |

Custom Mode allows players to configure the maximum number
between 2 and 1,000,000 and the number of attempts between
1 and 15.

## Controls

| Key       | Action                       |
|:---------:|:-----------------------------|
| 0–9       | Enter numerical input        |
| Enter     | Submit guess or start game   |
| Backspace | Delete last digit            |
| R         | Play again after game over   |
| M         | Return to menu               |
| Escape    | Exit secondary menus         |
| Tab       | Switch Custom Mode fields    |

## Purpose and Insight
I designed this project to improve my skills in Python, Pygame,
and software development as a whole. Throughout development,
I utilized external libraries, modular programming, functions,
data structures, and graphical user interface (GUI) design 
to create an interactive and enjoyable player experience. 

This project allowed me to gain practical experience in:
- Event-driven programming
- Game state management
- Persistent data storage with JSON
- Reusable Python modules
- Audio and visual integration
- Input validation and error handling
- Dynamic gameplay configuration
- Debugging and problem-solving
- Version control using Git and GitHub

## Screenshots

### Main Menu
![Main Menu](screenshots/main_menu.png)

### Gameplay
![Gameplay](screenshots/gameplay.png)

### Achievement Unlock
![Achievement Unlock](screenshots/achievement.png)

### Custom Mode
![Custom Mode](screenshots/custom_mode.png)

### Statistics
![Statistics](screenshots/statistics.png)

### Developer Credits
![Developer Credits](screenshots/credits.png)

## Technologies Used
- Python
- Pygame Community Edition (pygame-ce)
- JSON
- Pathlib
- Git & GitHub

## Installation

Ensure Python 3 is installed.

Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Launch the game:

```bash
python3 game.py
```

## Asset Credits
### Music
- Composer: Kevin MacLeod
- Tracks: Monkeys Spinning Monkeys, Acid Jazz
- Source: [Incompetech](https://incompetech.com/)
- License: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/)

### Sound Effects
- Source: [Pixabay](https://pixabay.com/sound-effects/)
- License: [Pixabay Content License](https://pixabay.com/service/license-summary/)

## Developer Credits
Designed and developed by **Broney Gadman**

**gnarlyhouse**

December 2026










