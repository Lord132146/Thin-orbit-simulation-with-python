import pygame

class MassPoint:
    def __init__(self,xpos,zpos):
        self.pos = [xpos,zpos]
        self.velocity = [0,0]
        self.acceleration = [0,0]
        self.mass = 1
        self.radius = 20
        self.trail = []
        self.dt = 0.01


    def draw(self,screen):
        pygame.draw.circle(screen,"grey",self.pos,self.radius)

        if len(self.trail) > 1:
            pygame.draw.lines(
            screen, (0, 255, 255), False, self.trail, 3
        )

    def update(self,force):
        self.acceleration[0] = force[0]
        self.acceleration[1] = force[1]

        self.velocity[0] += self.acceleration[0]* self.dt
        self.velocity[1] += self.acceleration[1]* self.dt

        self.pos[0] += self.velocity[0]*self.dt
        self.pos[1] += self.velocity[1]*self.dt

        self.trail.append((self.pos[0],self.pos[1]))
        self.trail = self.trail[-100:]

        
        