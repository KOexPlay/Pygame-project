import pgzrun
import random
WIDTH = 500
HEIGHT = 500
TITLE = "Card Game"
actor1 = Actor("alien.png")
actor1.pos = 250, 400
#rectV = Rect(230, 250, widthV, heightV)
#rectH = Rect(230, 150, widthH, heightH)
#circ1 = Circle(100, 200, 50)

def draw():
    #screen.draw.rect(rectH, "yellow")
    heightV = 200
    widthV = 100
    heightH = 100
    widthH = 200
    red = 255
    green = 255
    blue = 255

    actor1.draw()
    screen.blit("spacebg", (0,0))
    for i in range(15):
        rectV = Rect(0, 0, widthV, heightV)
        rectV.center = 200, 200
        screen.draw.rect(rectV, (red, green, blue))
        heightV -= 10
        widthV += 10
        red = random.randint(0,255)
        green = random.randint(0,255)
        blue = random.randint(0,255)

pgzrun.go()