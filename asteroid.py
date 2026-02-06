from circleshape import *
from constants import *
from logger import *
import random

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    
    def draw(self, screen):

        #Before drawing, check if asteroid when off screen. If it did, teleport it to opposite edge.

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

        #Draw asteroid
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

            #Create 2 new asteroids. They start are the same location as the old asteroid. They are ASTER_MIN_RADIUS samller than their parent, plus up to 10 units smaller for variance.
            #Size is clamped to ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, max(self.radius - ASTEROID_MIN_RADIUS - random.uniform(0,10), ASTEROID_MIN_RADIUS))
            asteroid2 = Asteroid(self.position.x, self.position.y, max(self.radius - ASTEROID_MIN_RADIUS - random.uniform(0,10), ASTEROID_MIN_RADIUS))

            #Set Velocity of new asteroids to velocity of the parent with a 20-50 degree and a random speed increase betwen 1.1 and 1.5
            asteroid1.velocity = self.velocity.rotate(random.uniform(20,50)) * random.uniform(1.1, 1.5)
            asteroid2.velocity = self.velocity.rotate(-random.uniform(20,50)) * random.uniform(1.1, 1.5)