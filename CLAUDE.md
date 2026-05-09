# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup & Run

```bash
pip install -r requirements.txt   # installs pygame (≥ 2.0 required)
python snake.py                   # or python3 snake.py
```

## Architecture

Single-file project: all game logic lives in `snake.py` inside the `SnakeGame` class (~200 lines).

- `__init__`: pygame setup, optional head image load (`IMG_7269.jpeg` — not present in repo, fallback to drawn circle), calls `reset()`
- `reset()`: initializes snake position, food, score, and game-state flags
- `run()`: outer loop (`game_over`), inner loop for game-over screen (`game_close`), event handling, collision detection, rendering
- `draw_snake()`: renders each body segment as a tapering circle with python-blotch markings using `random.seed(i)` per segment for deterministic patterns; renders the head as either the circular-masked image or a fallback circle
- `get_circular_surface()`: applies a circular alpha mask to the head image via `pygame.BLEND_RGBA_MIN`

## Known Quirks

- `IMG_7269.jpeg` is intentionally absent; the `except` block in `__init__` handles the fallback.
- `random.seed(i)` in `draw_snake()` is deliberate — it pins blotch randomness per segment without affecting global RNG state (reset via `random.seed()` after each segment).
- `pygame.BLEND_RGBA_MIN` requires pygame ≥ 2.0.
- `pygame.font.SysFont("bahnschrift", ...)` is Windows-specific; it silently falls back to the default font on other platforms.
- No tests, linters, formatters, or CI exist in this project.
