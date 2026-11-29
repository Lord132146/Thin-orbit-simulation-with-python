import pygame

class MassPoint:
    def __init__(self,xpos,zpos,color,radius):
        self.posReal = [xpos,zpos]
        self.velocity = [0.34,0.0]    #change here to get initiall velocity
        self.acceleration = [0.0,0.0]
        self.mass = 1
        self.radius = radius
        self.trail = []
        self.dt = 0.01
        self.posScreen = [0,0]
        self.color = color
        self.energyList = []


    def draw(self,screen):
        pygame.draw.circle(screen,self.color,self.posScreen,self.radius)

        if len(self.trail) > 1:
            pygame.draw.lines(
            screen, (0, 255, 255), False, self.trail, 3
        )

    def update(self,force):
        self.acceleration[0] = force[0]/self.mass
        self.acceleration[1] = force[1]/self.mass

        self.velocity[0] += self.acceleration[0]* self.dt
        self.velocity[1] += self.acceleration[1]* self.dt

        self.posReal[0] += self.velocity[0]*self.dt
        self.posReal[1] += self.velocity[1]*self.dt


        self.update_screen_pos()

        self.trail.append((self.posScreen[0],self.posScreen[1]))
        self.trail = self.trail[-20000:]

    #runge kutte method 
    def update2(self,force):
        pass

    def give_pos(self):
        return self.posReal

    def update_screen_pos(self):
        center_x = 400
        center_y = 300
        scale = 100


        self.posScreen[0] = center_x + self.posReal[0]  *scale
        self.posScreen[1] =  center_y -self.posReal[1] *scale

    #initiall energy
    def Set_start_energy(self,V):
        T = (self.velocity[0]**2 + self.velocity[1]**2)/2
    
        self.E0 = V + T
        
        

    def current_energy(self,V):
        T = (self.velocity[0]**2 + self.velocity[1]**2)/2
        
        self.E = T + V 
        

    def draw_text(self,screen,font , x, y):
        self.energyList.append(self.E/self.E0)
        text_surface = font.render(f"Energy ratio: {self.E/self.E0:.7f}", True, (255, 255, 255))
        screen.blit(text_surface, (x, y))

    def end(self):
        print(f"Max energy: {max(self.energyList):.7f}\nMin energy: {min(self.energyList):.7f}\nError: {(max(self.energyList)-min(self.energyList))/2:.7f}")
        