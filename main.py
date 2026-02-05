import pygame
from constants import *
from logger import log_state

def main():
    print("Starting Asteroids with pygame version:", pygame.__version__)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # Game loop
    while True:
        # 1. Log current game state
        log_state()

        # 2. Process events (keep window responsive)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # 3. Draw frame: fill screen with black
        screen.fill("black")

        # 4. Flip display to show new frame
        pygame.display.flip()   

if __name__ == "__main__":
    main()
