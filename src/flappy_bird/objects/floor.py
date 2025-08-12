"""A module defining the Floor class for the Flappy Bird game.

The Floor class represents the scrolling ground at the bottom of the screen.
Multiple floor sprites are used to create a seamless looping effect.
"""

import pygame

from flappy_bird import assets, config
from flappy_bird.layer import Layer


class Floor(pygame.sprite.Sprite):
    """Represents a floor segment that scrolls horizontally.

    The floor moves from right to left to simulate bird movement.
    It loops seamlessly when it exits the screen.
    """

    def __init__(self, ind: int, *groups: pygame.sprite.AbstractGroup) -> None:
        """Initialize a floor segment at a given position.

        Args:
            ind: Index to determine starting x-position (0 or 1 for tiling).
            *groups: Sprite groups to add this floor to.

        """
        self._layer = Layer.FLOOR
        self.image = assets.get_image("base")
        self.floor_width = self.image.get_width()
        self.rect = self.image.get_rect(
            bottomleft=(self.floor_width * ind, config.SCREEN_HEIGHT),
        )

        super().__init__(*groups)

    def update(self) -> None:
        """Scroll the floor left and loop it when out of view."""
        self.rect.x -= config.FLOOR_SCROLL_SPEED

        if self.rect.right <= 0:
            self.rect.x = self.floor_width
