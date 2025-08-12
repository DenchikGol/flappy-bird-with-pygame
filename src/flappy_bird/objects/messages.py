"""A module defining message sprites for the Flappy Bird game.

This module provides UI message classes such as game start and game over,
centered on the screen using predefined images.
"""

import pygame

from flappy_bird import assets, config
from flappy_bird.layer import Layer


class Message(pygame.sprite.Sprite):
    """Base class for on-screen messages.

    Displays a centered image (e.g., 'message' or 'gameover') in the UI layer.
    """

    def __init__(self, image_name: str, *groups: pygame.sprite.AbstractGroup) -> None:
        """Initialize a message with the given image.

        Args:
            image_name: Name of the image asset to display.
            *groups: Sprite groups to add this message to.

        """
        self._layer = Layer.UI
        self.image = assets.get_image(image_name)
        self.rect = self.image.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2),
        )
        super().__init__(*groups)


class GameOverMessage(Message):
    """Displays the 'game over' message."""

    def __init__(self, *groups: pygame.sprite.AbstractGroup) -> None:
        """Initialize the game over message."""
        super().__init__("gameover", *groups)


class GameStartMessage(Message):
    """Displays the 'start game' message."""

    def __init__(self, *groups: pygame.sprite.AbstractGroup) -> None:
        """Initialize the game start message."""
        super().__init__("message", *groups)
