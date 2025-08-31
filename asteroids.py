import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        # Draw the asteroid as a gray circle outline
        pygame.draw.circle(surface, "gray", 
                           (self.position.x, self.position.y), self.radius, 2)

    def update(self, dt):
        # Update the asteroid's position based on its velocity and time delta
        self.position += self.velocity * dt

    def split(self):
        """
        Split the asteroid into two smaller asteroids if possible.
        Each new asteroid moves in a slightly different direction and faster.
        """
        self.kill()
        if self.radius > ASTEROID_MIN_RADIUS:
            random_angle = random.uniform(20, 40)
            vel1 = self.velocity.rotate(random_angle) * 1.2
            vel2 = self.velocity.rotate(-random_angle) * 1.2
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            a1 = Asteroid(self.position.x, self.position.y, new_radius)
            a2 = Asteroid(self.position.x, self.position.y, new_radius)
            a1.velocity = vel1
            a2.velocity = vel2
            return [a1, a2]
        else:
            return []