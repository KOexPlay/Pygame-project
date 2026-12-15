import random
import pygame
pygame.init()
screen = pygame.display.set_mode((500,500))
screen.fill("#3E2612")
font = pygame.font.SysFont("Sariff", 20)

cards = [["Melee1",3], ["Melee2",4], ["Melee3",4], ["Melee4",4], ["Siege1",8], ["Siege2",6], ["Archer1",5], ["Archer2",3]] # All cards in the deck
random.shuffle(cards)
print(cards)
playerHand = cards[:4]
npcHand = cards[4:]

playerCards = []
npcCards = []

def cardDraw(x, y,cardunit):
    card = pygame.Rect(x, y, 50, 68)
    border = pygame.Rect(x, y, 50, 68)
    pygame.draw.rect(screen, "#FFFFFF", card, border_radius=5)
    pygame.draw.rect(screen, "#FFB702", border, width = 3, border_radius = 5)
    name = font.render(cardunit[0], True, "black")
    power = font.render(str(cardunit[1]), True, "Black")
    screen.blit(name, (x, y+20))
    screen.blit(power, (x, y+5))

running = True
while running:
    cardDraw(100, 100, cards[0])
    cardDraw(200, 100, cards[1])
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.update()
pygame.quit()