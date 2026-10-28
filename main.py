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

        self.pointMass = MassPoint(self.force.give_pos()[0],self.force.give_pos()[1])

        # Clock for FPS
        self.clock = pygame.time.Clock()

        # Running state
        self.running = True


        font = pygame.font.SysFont("Arial", 22)
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    
    
    def update(self):
        self.force.get_pos(self.pointMass.give_pos())
        self.pointMass.update([self.force.force(self.force.F_x) , self.force.force(self.force.F_z)])


    def draw(self):
        # Fill background
        self.screen.fill((30, 30, 40))

        self.pointMass.draw(self.screen)


        # Update display
        pygame.display.flip()
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()

            # Limit FPS
            self.clock.tick(60)



if __name__ == "__main__":
    game = App()
    game.run()



