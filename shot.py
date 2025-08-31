import pygame
from circleshape import CircleShape

SHOT_COLOR = "blue"  # Use a constant for color

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        """Draw the shot as a blue circle outline."""
        pygame.draw.circle(surface, SHOT_COLOR, 
                           (self.position.x, self.position.y), self.radius, 2)

    def update(self, dt):
        """Update the shot's position based on its velocity and time delta."""
        self.position += self.velocity * dt