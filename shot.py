from circleshape import *
from constants import *

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.rotation = 0
        self.velocity = pygame.Vector2(0,1)
        
    def draw(self, screen_object):
        pygame.draw.circle(screen_object, "white",self.position,self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def rotate(self, rotation, dt):
        unit_vector = self.velocity
        rotated_vector = unit_vector.rotate(rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SHOOT_SPEED
        self.velocity = rotated_with_speed_vector
