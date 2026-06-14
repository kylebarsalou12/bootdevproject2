import random

import pygame

from circleshape import CircleShape
from constants import *
from logger import log_event, log_state


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            new_vec = self.velocity.rotate(angle)
            new_vec2 = -self.velocity.rotate(angle)
            new_rad = self.radius - ASTEROID_MIN_RADIUS
            split1 = Asteroid(self.position.x, self.position.y, new_rad)
            split2 = Asteroid(self.position.x, self.position.y, new_rad)
            split1.velocity = new_vec * 1.2
            split2.velocity = new_vec2 * 1.2
