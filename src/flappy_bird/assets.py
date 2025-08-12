"""Assets to develop the Flappy Bird Game."""

import logging
from pathlib import Path

import pygame

logger = logging.getLogger(__name__)
sprites: dict[str, pygame.Surface] = {}
audios: dict[str, pygame.mixer.Sound] = {}


def load_images() -> None:
    """Load PNG images from the sprites directory.

    The images are stored with their respective file stem as the key.
    """
    if sprites:
        return
    path = Path(__file__).parent.parent.parent / "assets" / "sprites"

    if not path.exists():
        error_message = f"Sprite directory not found: {path}"
        logger.error(error_message)
        raise FileNotFoundError(error_message)

    for file in path.iterdir():
        if file.suffix.lower() == ".png":
            try:
                name = file.stem
                sprites[name] = pygame.image.load(file).convert_alpha()
                logger.debug("Loaded image: %s", name)
            except pygame.error as e:
                logger.warning("Skipped invalid image %s: %s", file, e)


def get_image(name: str) -> pygame.Surface:
    """Retrieve a loaded image by its name.

    Raises:
        KeyError: If the image is not loaded (call load_images() first).

    Example:
        >>> load_images()
        >>> bird_img = get_image("bird")

    """
    try:
        return sprites[name]
    except KeyError:
        logger.exception(
            "Image '%s' not found. Available: %s",
            name,
            list(sprites.keys()),
        )
        raise


def load_sounds() -> None:
    """Load WAV sounds from the sprites directory.

    The sounds are stored with their respective file stem as the key.
    """
    if audios:
        return
    path = Path(__file__).parent.parent.parent / "assets" / "audio"

    if not path.exists():
        error_message = f"Sprite directory not found: {path}"
        logger.error(error_message)
        raise FileNotFoundError(error_message)

    for file in path.iterdir():
        if file.suffix.lower() == ".wav":
            try:
                name = file.stem
                audios[name] = pygame.mixer.Sound(file)
                logger.debug("Loaded sound: %s", name)
            except pygame.error as e:
                logger.warning("Skipped invalid sound %s: %s", file, e)


def get_sound(name: str) -> pygame.mixer.Sound:
    """Retrieve a loaded sound by its name.

    Raises:
        KeyError: If the sound is not loaded (call load_sounds() first).

    Example:
        >>> load_sounds()
        >>> wing_audio = get_sound("wing")

    """
    try:
        return audios[name]
    except KeyError:
        logger.exception(
            "Sound '%s' not found. Available: %s",
            name,
            list(audios.keys()),
        )
        raise
