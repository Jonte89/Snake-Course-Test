# AGENTS.md

## Setup & Run
- **Install**: `pip install -r requirements.txt` (installs `pygame`)
- **Run**: `python snake.py` (or `python3`)

## Project Structure
- `snake.py` — single file, single `SnakeGame` class, ~200 lines
- `requirements.txt` — only dependency: `pygame`
- No tests, linters, formatters, CI, or git repository exist

## Known Quirks
- `IMG_7269.jpeg` referenced in code but **not present** in repo — handled gracefully with fallback head rendering
- `pygame.BLEND_RGBA_MIN` requires **pygame ≥ 2.0**
- Uses `pygame.font.SysFont("bahnschrift", ...)` — font name is a hint; `SysFont` falls back to default if unavailable (non-Windows systems will look different)
- `random.seed(i)` in `draw_snake()` produces deterministic blotch patterns per segment — intentionally not using the global RNG state

## Entrypoint
`SnakeGame` class → call `SnakeGame().run()` from `__main__` block.
