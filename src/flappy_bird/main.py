"""The main module for the Flappy Bird game."""

import pygame

from flappy_bird import assets, config
from flappy_bird.game import Game
from flappy_bird.logger import setup_logger


def main() -> None:
    """Initialize and run the main game loop for Flappy Bird.

    This function sets up the pygame environment, initializes the game assets
    and logger, and creates the game window. The main game loop is executed,
    which handles events, updates game state, draws game elements to the screen,
    and refreshes the display. The loop continues until a quit event is detected,
    at which point pygame is properly shut down.
    """
    pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
    pygame.init()
    pygame.mixer.init()
    setup_logger()

    screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
    pygame.display.set_caption("Flappy Bird")

    clock = pygame.time.Clock()
    running = True

    assets.load_images()
    assets.load_sounds()

    game = Game()

    while running:
        clock.tick(config.FPS)

        for event in pygame.event.get():
            try:
                game.handle_event(event)
            except SystemExit:
                running = False

        game.update()
        game.draw(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
