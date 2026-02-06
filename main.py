import pygame # type: ignore
from constants import *
from logger import *
from player import *
from asteroid import *
from asteroidfield import *
from shot import *
from scoreboard import *
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    timer = 0
    player1_timer = 0
    player2_timer = 0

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
    ScoreBoard.containers = (drawable)

    #create our player(s)
    player1 = Player((SCREEN_WIDTH/2)+15, SCREEN_HEIGHT/2, 1)
    player2 = Player((SCREEN_WIDTH/2)-15, SCREEN_HEIGHT/2, 2)

    #Create scoreboard
    score_board = ScoreBoard(0)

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
            if a.collides_with(player1):
                log_event("player1_hit")

                #If the player is not on cooldown, they can be "killed"
                #Really we just move them back to the center and disable them
                if (player1.invc_cooldown < 2):
                    player1.position.x = SCREEN_WIDTH/2 + 15
                    player1.position.y = SCREEN_HEIGHT/2
                    player1.velocity = pygame.Vector2(0,0)
                    player1.invc_cooldown = RESPAWN_TIME + INVINCIBILITY_TIME
                    player1.lives -= 1
                    if player1.lives <= 0:
                        player1.kill()
                        if player2 not in drawable:
                            sys.exit()
                            pass

            elif a.collides_with(player2):
                log_event("player2_hit")

                #If the player is not on cooldown, they can be "killed"
                #Really we just move them back to the center and disable them
                if (player2.invc_cooldown < 2):
                    player2.position.x = SCREEN_WIDTH/2 - 15
                    player2.position.y = SCREEN_HEIGHT/2
                    player2.velocity = pygame.Vector2(0,0)
                    player2.invc_cooldown = RESPAWN_TIME + INVINCIBILITY_TIME
                    player2.lives -= 1
                    if player2.lives <= 0:
                        player2.kill()
                        if player1 not in drawable:
                            sys.exit()
                            pass
           
        #Check collision between all asteroids and all shots
        for a in asteroids:
            for s in shots:
                if a.collides_with(s):
                    log_event("asteroid_shot")
                    a.split()
                    s.kill()

                    #update score when hitting an asteroid
                    score_board.add_point()


        #draw all objects in drawable group
        for x in drawable:
            x.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60) / 1000
        timer += 1
        if (timer % 60 == 0):
            pass

if __name__ == "__main__":
    main()