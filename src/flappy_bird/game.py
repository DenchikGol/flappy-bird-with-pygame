"""The main game module for the Flappy Bird game.

This module contains the main game class and sets up the game environment.
"""

import logging

import pygame

from flappy_bird import assets, config
from flappy_bird.game_states import GameState
from flappy_bird.objects import (
    Background,
    Bird,
    Floor,
    GameOverMessage,
    GameStartMessage,
    Pipe,
    Score,
)

logger = logging.getLogger(__name__)


class Game:
    """The main game class for the Flappy Bird game."""

    def __init__(self) -> None:
        """Initialize the game.

        Sets the initial state to GameState.MENU and sets up the sprite groups,
        pipe event, and game messages.
        """
        self.state = GameState.MENU
        self.sprites = pygame.sprite.LayeredUpdates()
        self.pipes = pygame.sprite.Group()
        self.pipe_create_event = pygame.USEREVENT
        self.bird: Bird | None = None
        self.score: Score | None = None
        self.game_start_message: GameStartMessage | None = None
        self.accepted_buttons_for_game = {pygame.K_SPACE, pygame.MOUSEBUTTONDOWN}
        self.setup()

    def setup(self) -> None:
        """Set up the game for the start of a new game.

        This method sets the game state to GameState.MENU, initializes the
        background and floor, and sets up the game start message. It should be
        called every time the game starts or restarts.
        """
        self.state = GameState.MENU
        Background(0, self.sprites)
        Background(1, self.sprites)
        Floor(0, self.sprites)
        Floor(1, self.sprites)

        self.game_start_message = GameStartMessage(self.sprites)

    def start(self) -> None:
        """Start a new game.

        This method sets the game state to GameState.PLAYING, creates a new bird
        and score, empties the pipes group, and starts the pipe creation event.
        It should be called when the game starts for the first time or when the
        game restarts.
        """
        logger.info("Game started")
        self.state = GameState.PLAYING
        self.bird = Bird(self.sprites)
        self.score = Score(self.sprites)
        self.pipes.empty()
        pygame.time.set_timer(self.pipe_create_event, config.PIPE_CREATE_INTERVAL)
        if self.game_start_message:
            self.game_start_message.kill()
            self.game_start_message = None

    def game_over(self) -> None:
        """End the game.

        This method should be called when the bird collides with a pipe or
        the ground. It will log the final score, set the game state to
        GameState.GAME_OVER, stop the pipe creation event, and show the game
        over message.
        """
        if self.state == GameState.GAME_OVER:
            return
        logger.info(
            "Game over. Final score is %s",
            self.score.points if self.score else 0,
        )
        self.state = GameState.GAME_OVER
        pygame.time.set_timer(self.pipe_create_event, 0)
        GameOverMessage(self.sprites)

    def restart(self) -> None:
        """Restart the game.

        This method sets the game state to GameState.MENU, empties the sprites
        and pipes groups, resets the bird and score, and sets up the game again.
        It should be called when the user wants to restart the game.
        """
        logger.info("Game restarted")
        self.state = GameState.MENU
        self.sprites.empty()
        self.pipes.empty()
        self.bird: Bird | None = None
        self.score: Score | None = None
        self.game_start_message: GameStartMessage | None = None
        self.setup()

    def draw(self, screen: pygame.Surface) -> None:
        """Draw all the sprites on the given screen."""
        self.sprites.draw(screen)

    def update(self) -> None:
        """Update all the sprites in the game.

        If the game is in the GameState.PLAYING state, this method will update
        all the sprites in the game. If the bird collides with a pipe, the game
        will end. If a pipe is passed, the score will be incremented. If the
        game is in the GameState.MENU or GameState.GAME_OVER state, this method
        will do nothing.
        """
        if self.state == GameState.PLAYING:
            self.sprites.update()

            if self.bird and self.bird.check_collision(self.pipes):
                assets.get_sound("hit").play()
                self.game_over()

            for pipe in self.pipes:
                if pipe.is_passed() and self.score:
                    self.score.score_increment()

        if self.state == GameState.MENU:
            pass
        if self.state == GameState.GAME_OVER:
            pass

    def handle_event(self, event: pygame.event.Event) -> None:
        """Handle a pygame event.

        This method should be called in the event loop of the game. It will
        handle the following events:

        - QUIT: Raise SystemExit to quit the game.
        - KEYDOWN while in the MENU state: Start the game.
        - KEYDOWN with the escape key while in the GAME_OVER state: Restart the
          game.
        - KEYDOWN with a flap button while in the PLAYING state: Make the bird
          flap.
        - USEREVENT while in the PLAYING state: Create a new pipe and add it to
          the pipes group.
        """
        if event.type == pygame.QUIT:
            raise SystemExit

        if (
            self.state == GameState.MENU
            and event.type == pygame.KEYDOWN
            and event.key in self.accepted_buttons_for_game
        ):
            self.start()

        if (
            self.state == GameState.GAME_OVER
            and event.type == pygame.KEYDOWN
            and event.key == pygame.K_ESCAPE
        ):
            self.restart()

        if self.state == GameState.PLAYING:
            if (
                event.type == pygame.KEYDOWN
                and event.key in self.accepted_buttons_for_game
                and self.bird
            ):
                self.bird.flap()
            if event.type == self.pipe_create_event:
                new_pipe = Pipe(self.sprites)
                self.pipes.add(new_pipe)
