import pygame

class MassPoint:
    def __init__(self,xpos,zpos):
        self.pos = [xpos,zpos]
        self.velocity = [0,0]
        self.acceleration = [0,0]
        self.mass = 1
        self.radius = 20
        self.trail = []


    def draw(self,screen):
        pygame.draw.circle(screen,"grey",self.pos,self.radius)

    def update(self,force):
        self.acceleration[0] = force[0]
        self.acceleration[1] = force[1]

        self.velocity[0] += self.acceleration[0]
        self.velocity[1] += self.acceleration[1]

        self.pos[0] += self.velocity[0]
        self.pos[1] += self.velocity[1]

        
        