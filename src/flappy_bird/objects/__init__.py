"""Public API for Flappy Bird game objects.

This module provides convenient access to the core sprite classes used in the game,
including Bird, Pipe, Floor, Background, messages, and Score. It enables clean imports
from 'flappy_bird.objects' without needing to access individual submodule paths.
"""

from flappy_bird.objects.background import Background
from flappy_bird.objects.bird import Bird
from flappy_bird.objects.floor import Floor
from flappy_bird.objects.messages import GameOverMessage, GameStartMessage
from flappy_bird.objects.pipe import Pipe
from flappy_bird.objects.score import Score

__all__ = [
    "Background",
    "Bird",
    "Floor",
    "GameOverMessage",
    "GameStartMessage",
    "Pipe",
    "Score",
]
