from circleshape import *
from constants import *
from logger import *
import random

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random.uniform(20,50)
            new_vector1 = self.velocity.rotate(random.uniform(20,50))
            new_vector2 = self.velocity.rotate(-random.uniform(20,50))

            asteroid1 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS - random.uniform(0,10))
            asteroid2 = Asteroid(self.position.x, self.position.y, self.radius - ASTEROID_MIN_RADIUS - random.uniform(0,10))

            asteroid1.velocity = self.velocity.rotate(random.uniform(20,50)) * 1.2
            asteroid2.velocity = self.velocity.rotate(-random.uniform(20,50)) * 1.2