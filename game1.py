import pygame
pygame.init()
import random
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode()
FPS = 60
x,y = 400, 300
speed = 5
size = 50
clock = pygame.time.Clock()
running = True
while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]: x -= speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]: x += speed
    if keys[pygame.K_UP] or keys[pygame.K_w]: y -= speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]: y += speed
    screen.fill((20, 20, 40))
    pygame.draw.rect(screen, (60, 200, 120), (x,y, size, size), border_radius=10)
    pygame.display.update()
    clock.tick(FPS)