import pygame # type: ignore
from constants import *
from logger import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    #Create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    #Set container fields
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    #create our player(s)
    player1 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2, 1)
    ##player2 = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2, 2)

    #Create the asteroid field
    asteroid_field = AsteroidField()

    #Game Loop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        #Cover entire screen in black at start of loop
        screen.fill("black")

        #Call update for all updatable group
        updatable.update(dt)

        #Check collision with player against every asteroid
        for a in asteroids:
            if a.collides_with(player1) or a.collides_with(player1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        #Check collision between all asteroids and all shots
        for a in asteroids:
            for s in shots:
                if a.collides_with(s):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()


        #draw all objects in drawable group
        for x in drawable:
            x.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
