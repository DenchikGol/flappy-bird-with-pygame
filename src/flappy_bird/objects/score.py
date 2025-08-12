"""Game score handling module.

Contains classes and functions for managing game scores.
"""

import pygame

from flappy_bird import assets, config
from flappy_bird.layer import Layer


class Score(pygame.sprite.Sprite):
    """A class to represent the score."""

    def __init__(self, *groups: pygame.sprite.AbstractGroup) -> None:
        """Initialize the score."""
        self._layer = Layer.UI
        self.images = list(map(assets.get_image, map(str, range(10))))
        self.image = self.images[0]
        self.score_width = self.image.get_width()
        self.rect = self.image.get_rect(
            center=(config.SCREEN_WIDTH // 2, 20),
        )
        self.points = 0
        self.need_recalc = False
        super().__init__(*groups)

    def update(self) -> None:
        """Update the score."""
        if self.need_recalc:
            self.__recalc()

    def score_increment(self) -> None:
        """Increment the score."""
        self.points += 1
        self.need_recalc = True

    def reset(self) -> None:
        """Reset the score."""
        self.points = 0

    def __recalc(self) -> None:
        digit = self.points
        score_digits = []
        while digit > 0:
            score_digits += [digit % 10]
            digit //= 10

        new_width = len(score_digits) * self.score_width
        new_image = pygame.Surface(
            (new_width, self.image.get_height()),
            pygame.SRCALPHA,
        )

        self.image = new_image
        self.rect = self.image.get_rect(
            center=(config.SCREEN_WIDTH // 2, 20),
        )
        x = 0
        for ind in score_digits[::-1]:
            self.image.blit(self.images[ind], (x, 0))
            x += self.score_width

        self.need_recalc = False
