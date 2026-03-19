import pygame
import random

from logger import log_event

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        return super().draw(screen)
    
    def update(self, dt):
        self.position += self.velocity * dt
        return super().update(dt)
    
    def split(self):
        self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            angle = random.uniform(20.0, 50.0)

            child_a = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)
            child_b = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS)

            child_a.velocity = self.velocity.rotate(angle) * 1.2
            child_b.velocity = self.velocity.rotate(-angle) * 1.2
