from circleshape import CircleShape
import pygame
from constants import *
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
        else:
            log_event("asteroid_split")
            # choose a random split angle between 20 and 50 degrees
            angle = random.uniform(20, 50)

            # create two new velocity vectors by rotating the current velocity
            v1 = self.velocity.rotate(angle)
            v2 = self.velocity.rotate(-angle)

            # new smaller radius
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            # spawn two new asteroids at the current position
            a1 = Asteroid(self.position.x, self.position.y, new_radius)
            a1.velocity = v1 * 1.2

            a2 = Asteroid(self.position.x, self.position.y, new_radius)
            a2.velocity = v2 * 1.2

            # remove the original asteroid
            self.kill()
