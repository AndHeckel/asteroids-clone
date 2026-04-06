from circleshape import CircleShape
import pygame.draw 
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame.sprite
import random
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle_delta = random.uniform(20, 50)
        angle1 = self.velocity.rotate(angle_delta)
        angle2 = self.velocity.rotate(-angle_delta)
        radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, radius)
        asteroid1.velocity = angle1 * 1.2
        asteroid2.velocity = angle2 * 1.2
        

        
