import pygame
import sys
from constants import *
from logger import log_state
from logger import log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids with pygame version:", pygame.__version__)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Timing Setup
    clock = pygame.time.Clock()
    dt = 0 # delta time in seconds since last frame

    # main.py, before creating the player instance
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)

    # Add AsteroidField
    AsteroidField.containers = (updatable,)
    asteroidfield = AsteroidField()

    # Add Shot
    Shot.containers = (updatable, drawable, shots)

    # Player in center
    player_x = SCREEN_WIDTH / 2
    player_y = SCREEN_HEIGHT / 2
    player = Player(player_x, player_y)



    # Game loop
    while True:
        # 1. Log current game state
        log_state()

        # 2. Process events (keep window responsive)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        # Update all updatable objects
        updatable.update(dt)  # Group.update calls each sprite's update(dt)

        # Collision detection
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        # Shot-asteroid collision check (NEW)
            for asteroid in asteroids:
                if asteroid.collides_with(player):
                    log_event("player_hit")
                    print("Game over!")
                    sys.exit()

                for shot in shots:
                    if asteroid.collides_with(shot):
                        log_event("asteroid_shot")
                        shot.kill()
                        asteroid.split()
                
        # 3. Draw frame: fill screen with black
        screen.fill("black")

        # Draw all drawable objects
        for sprite in drawable:
            sprite.draw(screen)  # draw each one individually

        # 5. Flip display to show new frame
        pygame.display.flip() 

        # 6. Limit FPS to 60 and compute dt (in seconds)
        dt = clock.tick(60)  / 1000
        

if __name__ == "__main__":
    main()
