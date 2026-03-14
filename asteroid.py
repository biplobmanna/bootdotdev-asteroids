import random

import pygame

from circleshape import CircleShape
from constants import (
    ASTEROID_MIN_RADIUS,
    ASTEROID_SPLIT_MAX_ANGLE,
    ASTEROID_SPLIT_MIN_ANGLE,
    LINE_WIDTH,
)
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            surface=screen,
            color="white",
            center=self.position,
            radius=self.radius,
            width=LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        # split into 2 smaller asteroids
        log_event("asteroid_split")
        random_angle = random.uniform(
            ASTEROID_SPLIT_MIN_ANGLE,
            ASTEROID_SPLIT_MAX_ANGLE,
        )
        rotated_velocity_vector1 = self.velocity.rotate(random_angle)
        rotated_velocity_vector2 = self.velocity.rotate(-random_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # creating the asteroids
        a1 = Asteroid(self.position[0], self.position[1], new_radius)
        a2 = Asteroid(self.position[0], self.position[1], new_radius)
        a1.velocity = rotated_velocity_vector1 * 1.2
        a2.velocity = rotated_velocity_vector2 * 1.2
