import pygame
import math
pygame.init()

WIDTH,HEIGHT = 800,600
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("pig")

pygame.display.update()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((25,0,40))
    pygame.draw.circle(screen,(255,255,255),(800,0),100)
    pygame.draw.circle(screen,(255,255,255),(0,600),100)
    pygame.draw.circle(screen,(255,255,255),(0,0),100)
    pygame.draw.circle(screen,(255,255,255),(800,600),100) 

    pygame.draw.rect(screen,(80,80,80),(10,10,780,580))
    pygame.draw.rect(screen,(100,60,60),(20,20,760,560))

    pygame.draw.circle(screen,(200,200,200),(800,0),90)
    pygame.draw.circle(screen,(200,200,200),(0,600),90)
    pygame.draw.circle(screen,(200,200,200),(0,0),90)
    pygame.draw.circle(screen,(200,200,200),(800,600),90) 

    pygame.display.update()


pygame.quit()