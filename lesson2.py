import pygame
import time
pygame.init()
screen = pygame.display.set_mode((500,500))
screen.fill("Blue")
title = pygame.display.set_caption("Testing testing")
font = pygame.font.SysFont("Sariff", 20)

rect1 = pygame.Rect(250, 250, 50, 100)
image = pygame.image.load(r"pygame\images\alien.png")
image1 = pygame.image.load(r"pygame\images\planet.jpg")
image1 = pygame.transform.scale(image1, (60, 60))


running = True
while running:
    pygame.draw.rect(screen, "white", rect1)
    pygame.draw.circle(screen, "white", (250, 100), 50, 10)

    screen.blit(image, (250, 40))
    pygame.display.update()
    time.sleep(2)
    screen.blit(image1, (100, 300))
    #pygame.display.update()
    text1 = font.render("Card1", True, "black")
    screen.blit(text1, (100, 295))


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.update()


pygame.quit()
