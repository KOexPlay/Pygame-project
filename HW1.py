import pgzrun
import time
import random
WIDTH = 1000
HEIGHT = 500
TITLE = "Shapes galore!"

def draw():
    #Shape one
    height = 150
    width = 200
    red = 255
    green = 255
    blue = 255

    for i in range(11):
        rect1 = Rect(0, 0, width, height)
        rect1.center = 100, 100
        screen.draw.rect(rect1, (red, green, blue))
        height -= 10
        width -= 10
        green = random.randint(0, 255)
        blue = random.randint(0, 255)
        red = random.randint(0, 255)

    #shape2
    height = 150
    width = 100

    for i in range(15):
        rect2 = Rect(0, 0, width, height)
        rect2.center = 360, 175
        screen.draw.rect(rect2, (red, green, blue))
        height -= 5
        width += 5
        red = random.randint(0,255)
        green = random.randint(0,255)
        blue = random.randint(0,255)




pgzrun.go()




