from circleshape import CircleShape
from constants import (PLAYER_RADIUS, PLAYER_TURN_SPEED, 
                       PLAYER_SPEED, SHOT_RADIUS, 
                       PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN)
import pygame
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0  # Player's facing direction in degrees
        self.shoot_cooldown = 0.0  # Time until next allowed shot

    def triangle(self):
        # Returns the three points of the player's ship triangle
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def rotate(self, direction, dt):
        # Rotates the player left or right
        if direction == "left":
            self.rotation -= PLAYER_TURN_SPEED * dt
        elif direction == "right":
            self.rotation += PLAYER_TURN_SPEED * dt
        self.rotation %= 360

    def move(self, dt):
        # Moves the player forward in the direction it is facing
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def update(self, dt):
        # Handles input and updates player state
        keys = pygame.key.get_pressed()
        new_shot = None

        if self.shoot_cooldown > 0:
            self.shoot_cooldown -= dt

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate("left", dt)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate("right", dt)
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)
        if keys[pygame.K_SPACE] and self.shoot_cooldown <= 0:
            new_shot = self.shoot()
            self.shoot_cooldown = PLAYER_SHOOT_COOLDOWN

        return new_shot

    def shoot(self):
        # Creates and returns a new Shot object in the direction the player is facing
        direction = pygame.Vector2(0, 1).rotate(self.rotation)
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        shot.velocity = direction * PLAYER_SHOOT_SPEED
        return shot
