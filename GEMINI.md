# Project Gemini Context: Snake Game

## Project Overview
This project is a classic implementation of the Snake game using Python and the `pygame` library. It features a snake that grows as it consumes food, collision detection with walls and itself, and a simple score tracking system.

- **Main Technologies:** Python 3.x, `pygame`.
- **Architecture:** The game is encapsulated within the `SnakeGame` class in `snake.py`, which handles initialization, the main game loop, event handling, and rendering.

## Building and Running
To set up and run the game, follow these steps:

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Run the Game:**
    ```bash
    python3 snake.py
    ```

## Development Conventions
- **Code Style:** Follows standard Python (PEP 8) conventions.
- **Game Loop:** Utilizes a standard `while` loop with `pygame.time.Clock().tick(SPEED)` for frame rate control.
- **Classes:** Prefers object-oriented design for game state management.
- **Colors & Constants:** Global constants are used for colors, window dimensions, and game parameters at the top of `snake.py`.
