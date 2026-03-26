from constants import *
from circleshape import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen_object):
        pygame.draw.circle(screen_object, "white",self.position,self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
