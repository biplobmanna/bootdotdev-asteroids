import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    # game setup
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame_clock = pygame.time.Clock()
    dt = 0  # delta time

    # groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # set the groups to the static classes
    Player.containers = (updatable, drawable)  # pyright: ignore[reportAttributeAccessIssue]
    Asteroid.containers = (asteroids, updatable, drawable)  # pyright: ignore[reportAttributeAccessIssue]
    AsteroidField.containers = updatable  # pyright: ignore[reportAttributeAccessIssue]
    Shot.containers = (shots, updatable, drawable)  # pyright: ignore[reportAttributeAccessIssue]

    # entities
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    # game loop
    while True:
        log_state()
        # pygame event loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # update
        updatable.update(dt)

        # collision
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        # drawing to screen
        screen.fill("black")
        for item in drawable:
            item.draw(screen)
        pygame.display.flip()

        # pause the game loop till 1/60th of the second has passed
        # this restricts the game loop to 60FPS
        dt = pygame_clock.tick(60) / 1000  # from ms to secs


if __name__ == "__main__":
    main()
