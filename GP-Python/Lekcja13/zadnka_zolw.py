import turtle

def rysuj_figure(boki, dlugosc, kolor):
    if boki < 3:
       print("Za mała ilość boków")
    else:
        kat = 360 / boki
        turtle.color(kolor)
        turtle.begin_fill()
        # Pętla rysująca figurę
        for i in range(boki):
            turtle.forward(dlugosc)
            turtle.right(kat)
        turtle.end_fill()

# rysuj_figure(3,100,"purple")
kolory = ["blue", "red", "pink", "black", "yellow"]
pozycje_x = [-200, -100, 0 , 100, 200] # 

def kwadraty():
    for i in range(5):
        
        turtle.up()
        turtle.goto(pozycje_x[i],0)
        turtle.down()
        
        turtle.color(kolory[i])

       # albo trojkat albo kwadrat
        if i %2 == 1:
            for _ in range(4):
                turtle.fd(50)
                turtle.left(90)
        else:
            for i in range(3):
                turtle.fd(60)
                turtle.left(120)
#kwadraty()


def polygon(sides, size):
  for i in range(sides):
    turtle.forward(size)
    turtle.left(360 / sides)

def spirala2():
    turtle.down()
    turtle.speed(1000000000000000)
    turtle.bgcolor('white')
    turtle.left(180)
    for i in range(1000):
        turtle.color(kolory[i%5])
        if i %2 == 1:
            for _ in range(4):
                turtle.fd(i+20)
                turtle.left(90)
        else:
            for i in range(3):
                turtle.fd(i+30)
                turtle.left(120)
        turtle.forward(5)
        turtle.left(5)
    
    
spirala2()







turtle.exitonclick()