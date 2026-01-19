import pygame

from logger import log_state

from constants import SCREEN_HEIGHT
from constants import SCREEN_WIDTH
from constants import BLACK


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids with pygame version: 2.6.1 Screen width: 1280 Screen height: 720")

    while True:
        log_state()
        screen.fill(BLACK)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        pygame.display.flip()


if __name__ == "__main__":
    main()
