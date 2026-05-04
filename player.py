import pygame
from circleshape import CircleShape
from constants import *
from shot import *




class Player(CircleShape):
    containers: tuple
    
    def __init__(self, x, y):
        self.radius = PLAYER_RADIUS
        super().__init__(x, y,self.radius )
        self.rotation = 0
        self.cooldown_timer = 0


    # in the Player class
    def triangle(self):
     forward = pygame.Vector2(0, 1).rotate(self.rotation)
     right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
     a = self.position + forward * self.radius
     b = self.position - forward * self.radius - right
     c = self.position - forward * self.radius + right
     return [a, b, c]



    def draw(self,screen):
       list = self.triangle()
       pygame.draw.polygon(screen,"white",list,LINE_WIDTH)

    
    def rotate(self,dt):
       self.rotation += PLAYER_TURN_SPEED * dt
    
    def update(self, dt):

        self.cooldown_timer -= dt

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            if self.cooldown_timer <= 0:
                self.shoot()

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rotate(dt)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rotate(-(dt))

        if keys[pygame.K_w] or keys[pygame.K_UP]:
            self.move(dt)
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            self.move(-(dt))

    def move(self,dt):
       unit_vector = pygame.Vector2(0, 1)
       rotated_vector = unit_vector.rotate(self.rotation)
       rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
       self.position += rotated_with_speed_vector 

    def shoot(self):
     shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
     shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
     self.cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS