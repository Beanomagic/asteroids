from random import uniform

import pygame

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float):
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface, ) -> None:
        _ = pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = uniform(20, 50)
        first_a_direction = self.velocity.rotate(angle)
        second_a_direction = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        a_1 = Asteroid(self.position.x, self.position.y, new_radius)
        a_1.velocity = first_a_direction * 1.2
        a_2 = Asteroid(self.position.x, self.position.y, new_radius)
        a_2.velocity = second_a_direction * 1.2
