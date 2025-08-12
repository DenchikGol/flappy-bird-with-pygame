"""Module to define the game states."""

from enum import IntEnum


class GameState(IntEnum):
    """An enum to represent the game states."""

    MENU = 1
    PLAYING = 2
    GAME_OVER = 3
