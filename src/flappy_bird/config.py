"""Configuration settings for the Flappy Bird game.

This module contains constants that define the game's settings, such as screen
dimensions, gravity, pipe and gap size.
"""

# screen settings
SCREEN_WIDTH: int = 288
SCREEN_HEIGHT: int = 512
BACKGROUND_SCROLL_SPEED: int = 2
FLOOR_SCROLL_SPEED: int = 3
FLOOR_HEIGHT: int = 112
FPS: int = 60

# bird physics
GRAVITY: float = 0.5
MAX_FALL_SPEED: float = 10.0
BIRD_FLAP_IMPULSE: float = -8.0
BIRD_X_COORDINATE: int = 70
BIRD_ANIMATION_SPEED: int = 5

# pipe parameters
PIPE_GAP: int = 130
MIN_PIPE_HEIGHT: int = 90
MAX_PIPE_HEIGHT: int = 300
PIPE_CREATE_INTERVAL: int = 1500
