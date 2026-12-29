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

cards = [["Melee1",3, "m"], ["Melee2",4, "m"], ["Melee3",4,"m"], ["Melee4",4,"m"], ["Siege1",8,"s"], ["Siege2",6,"s"],["Siege3",8,"s"],["Siege4",6,"s"], ["Archer1",5,"a"], ["Archer2",3,"a"],["Archer3",3,"a"],["Archer4",3,"a"],["Archer5",5,"a"],["Siege5",10,"s"]] # All cards in the deck
#cards = [["Melee1",3], ["Melee2",4], ["Melee3",4], ["Melee4",4], ["Siege1",8], ["Siege2",6],["Siege3",8],["Siege4",6], ["Archer1",5], ["Archer2",3],["Archer3",3],["Archer4",3],["Archer5",5],["Siege5",10],["Archer1",5], ["Archer2",3],["Archer3",3],["Archer1",5], ["Archer2",3],["Archer3",3],["Archer1",5], ["Archer2",3],["Archer3",3]] # All cards in the deck
#cards = [["Melee1",3], ["Melee2",4], ["Melee3",4], ["Melee4",4], ["Siege1",8], ["Siege2",6], ["Archer1",5], ["Archer2",3]] # Old four version
#print(len(cards))
random.shuffle(cards)
playerHand = cards[:7]
npcHand = cards[7:] #ok ori 4 BUT put in more cards to test stuff so 14 in tot so 7 instead

playerCards = []
npcCards = []

pMelee = []
pArcher = []
pSiege = []

def cardDraw(x, y,cardunit, hovered=False):
    card = pygame.Rect(x, y, 50, 68)
    border = pygame.Rect(x, y, 50, 68)
    pygame.draw.rect(screen, "#FFFFFF", card, border_radius=5)
    name = font.render(cardunit[0], True, "black")
    power = font.render(str(cardunit[1]), True, "Black")
    screen.blit(name, (x, y+20))
    screen.blit(power, (x, y+5))
    hovered = card.collidepoint(pygame.mouse.get_pos())
    if hovered == True:
        pygame.draw.rect(screen, "#FFB702", border, width = 4, border_radius = 5)
    else:
        pygame.draw.rect(screen, "#FFFFFF", border, width = 3, border_radius = 5)
    return card

def rackArrange(rowWidth, rowStart, rowY, numOfCards, list=playerHand):
##spacing on layout##
    buffer = 10 # spacing originally 5 pixels. #originaly called spacing then changed to be consice
    block = ((50 + buffer)*numOfCards)#gets rid of extra buffer at end, when doing that cards don't show at all.
    poleSpacing = (rowWidth-(block-10)) // 2
    position = 0#originally called x as place holder
    startPos = rowStart+poleSpacing
    if block < rowWidth:
        for i in range(numOfCards):
            card = cardDraw(startPos+position,rowY, list[i])  #starting pos + buffer(initial no buffer) + width of card(50)
            position = (50*(i+1)) + buffer*(i+1) #originaly had before statement as I could use i being zero to make 50 zero, but buffer wouldn't be multiplied so that won't go to zero and card won't start at start pos in begining. So placed after statement, and i+1 to get next thing.
            if list == playerHand:
                playerCards.append(card)
            #realised first two cards where doing correctly others weren't, so I then did buffer*(i+1) then it worked so... yay
            #tested with 14 cards... IT WORKS MUAH HAHAHAHAHAHAHAHAHA, FIRST TRY, HA

    
    elif block > rowWidth:
        #so basic equation is cut down pixels = block-rowWidth. So if I want cut down pixels to be 0, then equation is 0 = (50+buffer)*numOfCards - 470, 470 being rowWidth eventually if its 10 cards, then b = -3, I need to figure out how to get that computationally... uh oh
        buffer = (-((50*numOfCards)-(rowWidth))//numOfCards)-1
        print(buffer)
        position = 0
        for i in range(numOfCards): #okay, first try better, then I realised I forgot to get change startPos to rowStart and make position = 0.
            position = (50*(i)) + buffer*(i)
            cardDraw(rowStart+position,rowY, list[i]) #Almost!, there is still a buffer there. I realised after printing buffer, its 3 not -3... WHY?!?!?!
            #Then I realised after 3 not -3 incident at time of writing... 10 seconds ago my new buffer formula forgot to make numerater negative. game log
## next time work on how to make it so the cards over lap when block of cards to big for row, starting with reducing buffer, then start overlap.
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
    rackArrange(470, 380, 530, len(playerHand))
    rackArrange(470, 450, 280, len(pMelee), pMelee)
    rackArrange(470, 450, 360, len(pArcher), pArcher)
    rackArrange(470, 450, 440, len(pSiege), pSiege)
    #ards over lap when block of cards to big for row, starting with reducing buffer, then start overlap.


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            for i in range(len(playerHand)):
                if playerCards[i].collidepoint(event.pos):
                    print(playerHand)
                    card = playerHand.pop(i)
                    print(card)
                    if card[2] == "m":
                        pMelee.append(card)
                    elif card[2] == "a":
                        pArcher.append(card)
                    else:
                        pSiege.append(card)
                    break
                    



        

    pygame.display.update()
pygame.quit()

