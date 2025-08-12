"""A module defining the Pipe class for the Flappy Bird game.

The Pipe class represents a pair of top and bottom pipes with a fixed gap that move
from right to left. It handles positioning, scrolling, and detection of when the
bird passes through.
"""

import random

import pygame

from flappy_bird import assets, config
from flappy_bird.assets import get_image
from flappy_bird.layer import Layer


class Pipe(pygame.sprite.Sprite):
    """A class to represent a pipe."""

    def __init__(self, *groups: pygame.sprite.AbstractGroup) -> None:
        """Initialize the pipe."""
        self._layer = Layer.PIPE
        self.gap_size = config.PIPE_GAP
        self.pipe_image = get_image("pipe-red")
        self.pipe_image_rect = self.pipe_image.get_rect()

        self.bottom_pipe = self.pipe_image
        self.bottom_pipe_rect = self.bottom_pipe.get_rect(
            topleft=(0, self.pipe_image_rect.height + self.gap_size),
        )

        self.top_pipe = pygame.transform.flip(
            surface=self.pipe_image,
            flip_x=False,
            flip_y=True,
        )
        self.top_pipe_rect = self.top_pipe.get_rect(topleft=(0, 0))

        self.image = pygame.Surface(
            (
                self.pipe_image_rect.width,
                self.pipe_image_rect.height * 2 + self.gap_size,
            ),
            pygame.SRCALPHA,
        )
        self.image.blit(self.bottom_pipe, self.bottom_pipe_rect)
        self.image.blit(self.top_pipe, self.top_pipe_rect)

        self.rect = self.image.get_rect(
            midleft=(
                config.SCREEN_WIDTH,
                random.uniform(config.MIN_PIPE_HEIGHT, config.MAX_PIPE_HEIGHT),  # noqa: S311
            ),
        )

        self.mask = pygame.mask.from_surface(self.image)
        self.passed = False

        super().__init__(*groups)

    def update(self) -> None:
        """Update the pipe."""
        self.rect.x -= config.BACKGROUND_SCROLL_SPEED

        if self.rect.right <= 0:
            self.kill()

    def is_passed(self) -> bool:
        """Check if the pipe has been passed."""
        if self.rect.x < config.BIRD_X_COORDINATE and not self.passed:
            self.passed = True
            assets.get_sound("point").play()
            return True
        return False
