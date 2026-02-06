from circleshape import *
from constants import *
from shot import *

class Player(CircleShape):
    def __init__(self, x, y, player_num):
        super().__init__(x,y, PLAYER_RADIUS)
        self.rotation = 0
        self.player_num = player_num
        self.shot_cooldown = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), width=2)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def update(self, dt):
        self.shot_cooldown -= dt
        keys = pygame.key.get_pressed()

        #Check wasd and only move player 2
        if keys[pygame.K_a] and self.player_num == 2:
            self.rotate(-dt)
        if keys[pygame.K_d] and self.player_num == 2:
            self.rotate(dt)
        if keys[pygame.K_w] and self.player_num == 2:
            self.move(dt)
        if keys[pygame.K_s] and self.player_num == 2:
            self.move(-dt)

        #Check arrows and only move player 1
        if keys[pygame.K_LEFT] and self.player_num == 1:
            self.rotate(-dt)
        if keys[pygame.K_RIGHT] and self.player_num == 1:
            self.rotate(dt)
        if keys[pygame.K_UP] and self.player_num == 1:
            self.move(dt)
        if keys[pygame.K_DOWN] and self.player_num == 1:
            self.move(-dt)
    
        #check enter and only fire for player 1
        if keys[pygame.K_KP_ENTER] and self.player_num == 1:
            if self.shot_cooldown < 0:
                self.shoot()
                self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS

        #check enter and only fire for player 2
        if keys[pygame.K_SPACE] and self.player_num == 2:
            self.shoot()

        

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
    
    def shoot(self):
        new_shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        new_shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED