import math
import pygame

from AtronomicalObjects.MassPoint import MassPoint

WIDTH = 800
HEIGHT = 600

class App:
    def __init__(self):
         # Initialize pygame
        pygame.init()

        # Window settings
        self.width = WIDTH
        self.height = HEIGHT

        # Create window
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Orbit around a thin ring simulation")

        self.pointMass = MassPoint(50,50)

        # Clock for FPS
        self.clock = pygame.time.Clock()

        # Running state
        self.running = True

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
    def update(self):
        self.pointMass.update([0.1,0])

        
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



