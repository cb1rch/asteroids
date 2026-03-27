import sys
import pygame
from constants import *
from logger import log_state
from logger import log_event
from player import *
from circleshape import *
from asteroid import *
from asteroidfield import *
from shot import *

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))

    game_clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    ship = Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    a_field = AsteroidField()
    
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
            
        screen.fill("black")

        updatable.update(dt)
        for a in asteroids:
            if a.collides_with(ship):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
            for s in shots:
                if s.collides_with(a):
                    log_event("asteroid_shot")
                    s.kill()
                    a.split()
                
        for d in drawable:
            d.draw(screen)

        pygame.display.flip()
        dt = game_clock.tick(60) / 1000
        print(dt)

        
if __name__ == "__main__":
    main()
