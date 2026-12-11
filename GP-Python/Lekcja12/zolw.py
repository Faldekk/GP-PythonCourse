from turtle import *
# “arrow”, “turtle”, “circle”, “square”, “triangle”, “classic”
def kwadrat():
    shape("turtle")
    speed(2)
    pensize(5)
    color('DarkViolet')
    bgcolor('DeepSkyBlue')
    fillcolor('White')
    begin_fill()
    
    for i in range(4):
        fd(100)
        left(90)
    end_fill()
    done()
def linie():
    up()
    goto(100,100)
    down()
    right(90)
    forward(200)
    up()
    goto(0,100)
    down()
    forward(200)
    up()
    goto(-100,100)
    down()
    forward(200)


def spirala2():
    speed(0)
    bgcolor('dark slate gray')
    color('aqua')

    for i in range(1000):
        circle(i)
        left(5)

    done()
from random import randint

def bazgroly():
    speed(10)
    while True:
        x = randint(300,400)
        y = randint(-100,100)
        goto(x,y)
        x = randint(300,400)
        y = randint(-100,100)
        goto(x,y)
bazgroly()
onscreenclick()
exitonclick()