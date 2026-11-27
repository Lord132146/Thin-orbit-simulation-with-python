import math
import pygame

from AtronomicalObjects.MassPoint import MassPoint
from Math.Force import Force 

WIDTH = 800
HEIGHT = 600

class App:
    def __init__(self):
         # Initialize pygame
        pygame.init()

        # Window settings
        self.width = WIDTH
        self.height = HEIGHT
        self.force = Force()

        # Create window
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Orbit around a thin ring simulation")

        self.pointMass = MassPoint(self.force.give_pos()[0],self.force.give_pos()[1],"grey",20)
        self.endpoint1 = MassPoint(1,0,"green",5)
        self.endpoint2 = MassPoint(-1,0,"green",5)
        # Clock for FPS
        self.clock = pygame.time.Clock()

        # Running state
        self.running = True


        self.font = pygame.font.SysFont("Arial", 22)

    def start(self):
        self.pointMass.Set_start_energy(self.force.potential(self.force.V))


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    
    
    def update(self):
        self.force.get_pos(self.pointMass.give_pos())
        self.pointMass.current_energy(self.force.potential(self.force.V))
        self.pointMass.update([self.force.force(self.force.F_x) , self.force.force(self.force.F_z)])
        self.endpoint1.update_screen_pos()
        self.endpoint2.update_screen_pos()


    def draw(self):
        # Fill background
        self.screen.fill((30, 30, 40))

        self.pointMass.draw(self.screen)
        self.pointMass.draw_text(self.screen,self.font,600,50)
        self.endpoint1.draw(self.screen)
        self.endpoint2.draw(self.screen)



        # Update display
        pygame.display.flip()
    def run(self):
        self.start()
        while self.running:
            self.handle_events()
            self.update()
            self.draw()

            # Limit FPS
            self.clock.tick(60)
        self.pointMass.end()



if __name__ == "__main__":
    game = App()
    game.run()



