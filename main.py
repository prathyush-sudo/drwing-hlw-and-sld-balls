#drawing a circle with pygame
import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
BLUE = (0, 0, 255)
screen.fill('black')
pygame.draw.circle(screen,BLUE,(400,200),50)
pygame.draw.circle(screen,BLUE,(300,100),100,5)
pygame.display.update()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.flip()
pygame.quit()