import pygame
import random

pygame.init()
screen = pygame.display.set_mode((1000, 650))
screen.fill("#3E2612")
title = pygame.display.set_caption("Gwent-like")
font = pygame.font.SysFont("Sariff", 20)

# card- 50, 68

eRectM = pygame.Rect(450, 170, 400, 70)
eRectA = pygame.Rect(450, 90, 400, 70)
eRectS = pygame.Rect(450, 10, 400, 70)
eHornM = pygame.Rect(380, 170, 52, 70)
eHornA = pygame.Rect(380, 90, 52, 70)
eHornS = pygame.Rect(380, 10, 52, 70)

pRectM = pygame.Rect(450, 280, 400, 70)
pRectA = pygame.Rect(450, 360, 400, 70)
pRectS = pygame.Rect(450, 440, 400, 70)
pHornM = pygame.Rect(380, 280, 52, 70)
pHornA = pygame.Rect(380, 360, 52, 70)
pHornS = pygame.Rect(380, 440, 52, 70)
pHand = pygame.Rect(380, 530, 470, 70)

pDiscard = pygame.Rect(860, 530, 52, 70)
eDiscard = pygame.Rect(860, 25, 52, 70)

pLeader = pygame.Rect(100, 530, 52, 70)
eLeader = pygame.Rect(100, 25, 52, 70)


## step1 ##

cards = [["Melee1",3], ["Melee2",4], ["Melee3",4], ["Melee4",4], ["Siege1",8], ["Siege2",6],["Siege3",8],["Siege4",6], ["Archer1",5], ["Archer2",3],["Archer3",3],["Archer4",3],["Archer5",5],["Siege5",10]] # All cards in the deck
#cards = [["Melee1",3], ["Melee2",4], ["Melee3",4], ["Melee4",4], ["Siege1",8], ["Siege2",6], ["Archer1",5], ["Archer2",3]] # Old four version
#print(len(cards))
random.shuffle(cards)
print(cards)
playerHand = cards[:7]
npcHand = cards[7:] #ok ori 4 BUT put in more cards to test stuff so 14 in tot so 7 instead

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

## step1 ##



running = True
while running:
    pygame.draw.rect(screen, "#9E744E", eRectM)
    pygame.draw.rect(screen, "#9E744E", eRectA)
    pygame.draw.rect(screen, "#9E744E", eRectS)
    pygame.draw.rect(screen, "#9E744E", eHornM)
    pygame.draw.rect(screen, "#9E744E", eHornA)
    pygame.draw.rect(screen, "#9E744E", eHornS)
    pygame.draw.rect(screen, "#9E744E", pHand)

    pygame.draw.rect(screen, "#9E744E", pRectM)
    pygame.draw.rect(screen, "#9E744E", pRectA)
    pygame.draw.rect(screen, "#9E744E", pRectS)
    pygame.draw.rect(screen, "#9E744E", pHornM)
    pygame.draw.rect(screen, "#9E744E", pHornA)
    pygame.draw.rect(screen, "#9E744E", pHornS)

    pygame.draw.rect(screen, "#503824", eDiscard)
    pygame.draw.rect(screen, "#503824", pDiscard)
    pygame.draw.rect(screen, "#503824", pLeader)
    pygame.draw.rect(screen, "#503824", eLeader)

    pygame.draw.circle(screen, "#E7E7E7", (355, 41), 25)
    pygame.draw.circle(screen, "#E7E7E7", (355, 121), 25)
    pygame.draw.circle(screen, "#E7E7E7", (355, 201), 25)
    pygame.draw.circle(screen, "#E7E7E7", (355, 311), 25)
    pygame.draw.circle(screen, "#E7E7E7", (355, 391), 25)
    pygame.draw.circle(screen, "#E7E7E7", (355, 471), 25)

    pygame.draw.circle(screen, "#E7E7E7", (250, 200), 25)
    pygame.draw.circle(screen, "#E7E7E7", (250, 470), 25)

    ##spacing on layout##

    rowWidth = 470#originally didn't use variable but realised I can resuse this for other rows so... setting that up now.
    rowStart = 380
    rowY = 530
    numOfCards = len(playerHand)#abstraction and decomp, so that if I change from 4 to 10 later on, then aaaaaaaaall goooood.
    buffer = 10 # spacing originally 5 pixels. #originaly called spacing then changed to be consice
    block = (50 + buffer)*numOfCards
    poleSpacing = (rowWidth-block) // 2
    x = 0
    startPos = rowStart+poleSpacing
    for i in range(numOfCards):
        cardDraw(startPos+x,rowY, playerHand[i])  #starting pos + buffer(initial no buffer) + width of card(50)
        x = (50*(i+1)) + buffer*(i+1) #originaly had before statement as I could use i being zero to make 50 zero, but buffer wouldn't be multiplied so that won't go to zero and card won't start at start pos in begining. So placed after statement, and i+1 to get next thing.
        #realised first two cards where doing correctly others weren't, so I then did buffer*(i+1) then it worked so... yay
        #tested with 14 cards... IT WORKS MUAH HAHAHAHAHAHAHAHAHA
    ## next time work on how to make it so the cards over lap when block of cards to big for row, starting with reducing buffer, then start overlap.
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.display.update()
pygame.quit()

