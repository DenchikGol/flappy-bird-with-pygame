"""A module defining the Bird class for the Flappy Bird game.

The Bird class represents the player-controlled bird that flaps, falls due to gravity,
animates between wing states, and checks for collisions with pipes and boundaries.
"""

import pygame

from flappy_bird import assets, config
from flappy_bird.layer import Layer


class Bird(pygame.sprite.Sprite):
    """Represents the player-controlled bird sprite.

    The bird is affected by gravity, can flap upward, and cycles through wing
    animations.
    It also supports pixel-perfect collision detection.
    """

    def __init__(self, *groups: pygame.sprite.AbstractGroup) -> None:
        """Initialize the bird sprite.

        Args:
            *groups: Sprite groups to add the bird to.

        """
        self._layer = Layer.PLAYER
        self.images = [
            assets.get_image("bluebird-upflap"),
            assets.get_image("bluebird-midflap"),
            assets.get_image("bluebird-downflap"),
            assets.get_image("bluebird-midflap"),
        ]
        self.image = self.images[1]
        self.rect = self.image.get_rect(
            topleft=(0, 70),
        )
        self.velocity_y = 0
        self.animation_counter = 0
        self.animation_index = 0
        self.mask = pygame.mask.from_surface(self.image)

        super().__init__(*groups)

    def update(self) -> None:
        """Apply gravity, update position, animate wings, and move into view."""
        self.velocity_y += config.GRAVITY
        self.velocity_y = min(self.velocity_y, config.MAX_FALL_SPEED)
        self.rect.y += int(self.velocity_y)

        self.animation_counter += 1
        if not self.animation_counter % config.BIRD_ANIMATION_SPEED:
            self.animation_index = (self.animation_index + 1) % len(self.images)
            self.image = self.images[self.animation_index]
            self.mask = pygame.mask.from_surface(self.image)

        if self.rect.x <= config.BIRD_X_COORDINATE:
            self.rect.x += config.BACKGROUND_SCROLL_SPEED

    def flap(self) -> None:
        """Make the bird flap upward."""
        assets.get_sound("wing").play()
        self.velocity_y = 0
        self.velocity_y += config.BIRD_FLAP_IMPULSE

    def check_collision(self, pipes: pygame.sprite.Group) -> bool:
        """Check for collision with pipes, floor, or ceiling.

        Args:
            pipes: Group of Pipe sprites to check collision against.

        Returns:
            True if a collision occurred, False otherwise.

        """
        pipe_collision = pygame.sprite.spritecollide(
            self,
            pipes,
            dokill=False,
            collided=pygame.sprite.collide_mask,
        )
        floor_collision = self.rect.bottom >= config.SCREEN_HEIGHT - config.FLOOR_HEIGHT
        ceiling_collision = self.rect.top <= 0

        return bool(pipe_collision) or floor_collision or ceiling_collision
