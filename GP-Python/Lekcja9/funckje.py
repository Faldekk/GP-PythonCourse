def przepis_na_kanapke():
    print("Posmaruj chleb masłem")
    print("Połoz szynke")
    print("Połóż ogórka")

przepis_na_kanapke()


# tworzymy funkcję która wypisuję x razy jakieś zdanie
def powtorz(ile_razy):
    for i in range(ile_razy):
        print(f"{i+1}. Zdanie ")

powtorz(3)

import random

def zlicz(lista, x):
    ile = 0
    for i in lista:
        if i == x:
            ile+=1
    return ile

lista = []
for i in range(20):
    lista.append(random.randint(1,10))
print(lista)
print(zlicz(lista, 6))

def bohater(sila, skok = 10, kondycja = 50):
    print(f"Siła: {sila}")
    print(f"Skok: {skok}")
    print(f"Kondycja: {kondycja}")
    return sila + skok + kondycja

bohater(50,100,100)


def kwadrat(liczba):
    return liczba ** 2

zmienna = kwadrat(5)

def suma_kwadratów(a, b):
    return kwadrat(a) + kwadrat(b)

print(suma_kwadratów(3,4))

def silnia(n):
    if n == 0 or n ==1:
        return 1
    return n * silnia(n-1)

print(f"Wynik: {silnia(5)}") # 120