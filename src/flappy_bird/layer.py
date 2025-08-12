"""Layers of the game."""

from enum import IntEnum, auto


class Layer(IntEnum):
    """An enum to represent the layers of the game."""

    BACKGROUND = auto()
    PIPE = auto()
    PLAYER = auto()
    FLOOR = auto()
    UI = auto()
