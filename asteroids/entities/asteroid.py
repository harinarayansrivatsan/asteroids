import random

import pygame

from asteroids.config import ASTEROID_MIN_RADIUS, ASTEROID_SPLIT_SPEED_FACTOR, LINE_WIDTH
from asteroids.entities.circleshape import CircleShape
from asteroids.utils.logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()

        if self.radius == ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        angle = random.uniform(20, 50)

        new_asteroid_1_vector = self.velocity.rotate(angle)
        new_asteroid_2_vector = self.velocity.rotate(-angle)

        new_asteroid_1_radius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid_2_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid_1 = Asteroid(self.position.x, self.position.y, new_asteroid_1_radius)
        asteroid_2 = Asteroid(self.position.x, self.position.y, new_asteroid_2_radius)

        asteroid_1.velocity = new_asteroid_1_vector * ASTEROID_SPLIT_SPEED_FACTOR
        asteroid_2.velocity = new_asteroid_2_vector * ASTEROID_SPLIT_SPEED_FACTOR
