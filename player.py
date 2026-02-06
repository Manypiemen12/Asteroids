from circleshape import *
from constants import *
from shot import *
import math

class Player(CircleShape):
    def __init__(self, x, y, player_num):
        super().__init__(x,y, PLAYER_RADIUS)
        self.rotation = 0
        self.player_num = player_num
        self.shot_cooldown = 0
        self.invc_cooldown = INVINCIBILITY_TIME

        self.lives = 5
        self.font = pygame.font.SysFont(None, 25)

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        ##Check if x position is less than the bleed cutoff value. If it is, add the bleed to get position back to 0, then add the screen width to jump to the far edge.
        if (self.position.x < -ASTEROID_EDGE_BLEED):
            self.position.x = self.position.x + ASTEROID_EDGE_BLEED + SCREEN_WIDTH + self.radius  

        ##Check if x posistion is greater than the scrren edge + the cutoff value. If it is, subtract the bleed to get back to the edge, then subtract the width to get back to 0.
        elif (self.position.x > SCREEN_WIDTH + ASTEROID_EDGE_BLEED):
            self.position.x = self.position.x - ASTEROID_EDGE_BLEED - SCREEN_WIDTH  - self.radius

        ##Check if y position is less than the bleed cutoff value. If it is, add the bleed to get position back to 0, then add the screen width
        if (self.position.y < -ASTEROID_EDGE_BLEED):
            self.position.y = self.position.y + SCREEN_HEIGHT + ASTEROID_EDGE_BLEED + self.radius 

        elif (self.position.y > SCREEN_HEIGHT + ASTEROID_EDGE_BLEED):
            self.position.y = self.position.y - SCREEN_HEIGHT - ASTEROID_EDGE_BLEED - self.radius

        #Causes the player to flash while invincible. Should not draw player if their cooldown is too high
        if (self.invc_cooldown < INVINCIBILITY_TIME) and (self.invc_cooldown % 2):
            text = self.font.render(str(self.lives), False, "white")
            screen.blit(text, (self.position.x-4,self.position.y-15))

            pygame.draw.polygon(screen, "white", self.triangle(), width=2)

        #Reduce invicibility time, clamped at 0
        self.invc_cooldown = max(self.invc_cooldown - 1, 1)



    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def update(self, dt):
        self.shot_cooldown -= dt
        keys = pygame.key.get_pressed()
        self.move(dt)

        #Check wasd and only move player 2
        if keys[pygame.K_a] and self.player_num == 2:
            self.rotate(-dt)
        if keys[pygame.K_d] and self.player_num == 2:
            self.rotate(dt)
        if keys[pygame.K_w] and self.player_num == 2:
            self.accelerate(dt)
        if keys[pygame.K_s] and self.player_num == 2:
            self.accelerate(-dt)

        #Check arrows and only move player 1
        if keys[pygame.K_LEFT] and self.player_num == 1:
            self.rotate(-dt)
        if keys[pygame.K_RIGHT] and self.player_num == 1:
            self.rotate(dt)
        if keys[pygame.K_UP] and self.player_num == 1:
            self.accelerate(dt)
        if keys[pygame.K_DOWN] and self.player_num == 1:
            self.accelerate(-dt)
    
        #check enter and only fire for player 1
        if keys[pygame.K_KP_ENTER] and self.player_num == 1:
            if self.shot_cooldown < 0:
                self.shoot()
                self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

        #check enter and only fire for player 2
        if keys[pygame.K_SPACE] and self.player_num == 2:
            if self.shot_cooldown < 0:
                self.shoot()
                self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

        
    def move(self, dt):

        #Everytime this is called, the player ship(s) move in a direction based on their current velocity
        self.position.x += self.velocity.x * dt
        self.position.y += self.velocity.y * dt

        #Then, the ship's velocity is slowed by an amount determined by the set "VELOCITY_DECAY", allowing them to come to a complete stop
        self.velocity.x -= math.copysign(VELOCITY_DECAY, self.velocity.x)
        self.velocity.y -= math.copysign(VELOCITY_DECAY, self.velocity.y)
        
    def accelerate(self,dt):

        #When the up arrow or w key are presses, the ship's velocity increases based on rotation
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.velocity = self.velocity + rotated_with_speed_vector
        self.velocity.clamp_magnitude_ip(0, PLAYER_SPEED)

    def shoot(self):
        new_shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        new_shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED