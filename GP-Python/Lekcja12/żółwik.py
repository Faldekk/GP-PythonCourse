from turtle import *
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
exitonclick()