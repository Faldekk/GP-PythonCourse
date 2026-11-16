# haslo = "Uwuwuewue"
# login = "fsagf"
# plogin= " "
# podanehaslo = " "
# while(haslo != podanehaslo and login != plogin):
#     plogin = input("Podaj login: ")
#     podanehaslo = input("Podaj hasło: ")
# print("Zalogowano")


import random as r

def petlagry():
    sliczba = r.randint(1,100)
    proby = 0
    while(True):
        proby+=1
        liczba = int(input("Podaj liczbe"))
        if(liczba == sliczba):
            print(f"Wygrałeś!!! Liczba prób: {proby}")
            break
        elif(liczba < sliczba):
            print("Większa")
        else:
            print("Mniejsza")
        

petlagry()
while (True):
    taknie = input("Czy chcesz grać dalej (y/n)?")
    if ("y" == taknie):
        petlagry()
    elif("n" == taknie):
        break
    else:
        print("Ale napisz y lub n")





