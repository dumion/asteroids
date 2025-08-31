import pygame
from constants import *
from player import Player
from asteroids import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def handle_shot_asteroid_collisions(asteroids, shots):
    """Handle collisions between shots and asteroids."""
    for asteroid in asteroids:
        for shot in shots:
            if asteroid.collision(shot):
                asteroid.split()
                shot.kill()


def handle_player_asteroid_collisions(asteroids, player):
    """Handle collisions between asteroids and the player."""
    for asteroid in asteroids:
        if asteroid.collision(player):
            print("Game Over")
            return True
    return False


def main():
    """Main game loop."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    # Sprite groups for updating and drawing
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Assign sprite containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    Shot.containers = (updatable, drawable, shots)
    AsteroidField.containers = (updatable,)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidField = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(clock.get_time() / 1000)

        handle_shot_asteroid_collisions(asteroids, shots)

        if handle_player_asteroid_collisions(asteroids, player):
            return

        screen.fill("black")

        # Draw all drawable objects
        for obj in drawable:
            obj.draw(screen)

        # Handle player shooting
        new_shot = player.update(clock.get_time() / 1000)
        if new_shot:
            updatable.add(new_shot)
            drawable.add(new_shot)

        pygame.display.flip()

        # Limit the framerate to 60 FPS
        clock.tick(60)


if __name__ == "__main__":
    main()
