# Asteroids

A classic Asteroids arcade game built from scratch with Python and pygame.

Navigate your ship through an asteroid field, shooting and dodging to survive as long as possible. Asteroids split into smaller fragments when hit, creating increasingly chaotic gameplay.

## Features

- **Asteroid splitting** — Large asteroids break into two smaller, faster fragments when shot, down to a minimum size
- **Shoot cooldown** — 0.3s cooldown between shots prevents spam firing
- **Collision detection** — Circle-based collision between the player, asteroids, and shots
- **Continuous asteroid spawning** — New asteroids appear from random screen edges every 0.8s
- **60 FPS game loop** — Smooth delta-time-based movement and rotation
- **Debug logging** — State snapshots and event logs written to JSONL files (first 16 seconds)

## Controls

| Key | Action |
|-----|--------|
| `W` | Move forward |
| `S` | Move backward |
| `A` | Rotate left |
| `D` | Rotate right |
| `Space` | Shoot |

## Getting Started

### Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) package manager

### Installation

```bash
git clone <repo-url>
cd asteroids-game
uv sync
```

### Run the Game

```bash
uv run python main.py
```

## Project Structure

```
asteroids-game/
├── main.py                        # Entry point and game loop
├── asteroids/
│   ├── config.py                  # Game constants (screen size, speeds, radii)
│   ├── entities/
│   │   ├── circleshape.py         # Base sprite class with position, velocity, collision
│   │   ├── player.py              # Player ship (movement, rotation, shooting)
│   │   ├── asteroid.py            # Asteroid (drawing, splitting on hit)
│   │   ├── shot.py                # Projectile fired by the player
│   │   └── asteroidfield.py       # Spawner that creates asteroids on a timer
│   └── utils/
│       └── logger.py              # JSONL logging for state snapshots and events
└── pyproject.toml                 # Project config, dependencies, ruff settings
```

## Architecture

**Sprite groups** — Game objects register into pygame sprite groups (`updatable`, `drawable`, `asteroids`, `shots`) via a class-level `containers` attribute set before instantiation. The base class `CircleShape.__init__` auto-adds each sprite to its assigned groups. The main loop calls `updatable.update(dt)` for logic and iterates `drawable` for rendering.

**Class hierarchy:**

- `CircleShape(pygame.sprite.Sprite)` — Base class providing `position`, `velocity`, `radius`, and `collides_with()` for circle-circle collision
- `Player` — Ship with triangle rendering, WASD movement, rotation, and shooting with cooldown
- `Asteroid` — Circular obstacle that splits into two smaller, faster asteroids when shot
- `Shot` — Projectile that travels in a straight line at the player's facing direction
- `AsteroidField` — Timer-based spawner that creates asteroids at random screen edges

## Configuration

All game constants live in `asteroids/config.py`:

| Constant | Default | Description |
|----------|---------|-------------|
| `SCREEN_WIDTH` / `SCREEN_HEIGHT` | 1280 x 720 | Window dimensions |
| `PLAYER_SPEED` | 200 | Ship movement speed (px/s) |
| `PLAYER_TURN_SPEED` | 300 | Ship rotation speed (deg/s) |
| `PLAYER_SHOOT_SPEED` | 500 | Shot velocity (px/s) |
| `PLAYER_SHOOT_COOLDOWN_SECONDS` | 0.3 | Minimum time between shots |
| `ASTEROID_MIN_RADIUS` | 20 | Smallest asteroid size (below this, destroyed) |
| `ASTEROID_KINDS` | 3 | Number of asteroid size tiers |
| `ASTEROID_SPAWN_RATE_SECONDS` | 0.8 | Time between new asteroid spawns |
| `ASTEROID_SPLIT_SPEED_FACTOR` | 1.2 | Speed multiplier when asteroids split |

## Development

```bash
# Lint
uv run ruff check .

# Format
uv run ruff format .
```

Ruff is configured with `line-length = 120` and rule sets: E, W, F, I, UP, SIM, RET, ARG, RUF.

## Tech Stack

- **Python 3.13** — Language
- **pygame 2.6.1** — Game engine and rendering
- **uv** — Package and project management
- **ruff** — Linting and formatting
