"""A module defining the Background class for the Flappy Bird game.

The Background class creates a horizontally scrolling background with seamless looping
using two adjacent segments. It supports infinite scrolling by repositioning off-screen
segments to maintain continuity.
"""

import logging

import pygame

from flappy_bird import assets, config
from flappy_bird.layer import Layer

logger = logging.getLogger(__name__)


class Background(pygame.sprite.Sprite):
    """Represents a scrolling background segment.

    Two instances are typically used side-by-side to create an infinite scrolling
    effect.
    Automatically wraps around when moving off-screen.
    """

    def __init__(self, ind: int, *groups: pygame.sprite.AbstractGroup) -> None:
        """Initialize a background segment.

        Args:
            ind: Index to set horizontal position (0 for left, 1 for right).
            *groups: Sprite groups to add this background to.

        """
        self._layer = Layer.BACKGROUND
        bg_image = assets.get_image("background-night")
        if bg_image.get_width() != config.SCREEN_WIDTH:
            logger.warning(
                "Background width (%d) != SCREEN_WIDTH (%d). "
                "This may cause visual glitches.",
                bg_image.get_width(),
                config.SCREEN_WIDTH,
            )
        self.image = bg_image
        self.rect = self.image.get_rect(topleft=(config.SCREEN_WIDTH * ind, 0))

        super().__init__(*groups)

    def update(self) -> None:
        """Scroll the background left and loop it when out of view."""
        self.rect.x -= config.BACKGROUND_SCROLL_SPEED

        if self.rect.right <= 0:
            self.rect.x = config.SCREEN_WIDTH
