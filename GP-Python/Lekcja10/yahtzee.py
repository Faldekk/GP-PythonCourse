import random

kosci = [2,1,3,6,4]
nazwy_punktow = ['Jedynki', 'Dwójki', 'Trójki', 'Czwórki', 'Piątki', 'Szóstki', 'Trzy jednakowe', 'Cztery jednakowe', 'Full', 'Duży Strit', 'Mały Strit', 'Generał', 'Szansa']
punkty = [''] * len(nazwy_punktow)

def rzut_koscmi(numery_kosci:str):
    for i in numery_kosci:
        index = int(i) - 1
        kosci[index] = random.randint(1,6)

def pokaz_kosci():
    print("___________________________")
    for i in range(len(kosci)):
        print(f'{i+1}. {kosci[i]}')
    print("___________________________")

def pokaz_tabele():
    print("___________________________")
    for i in range(len(nazwy_punktow)):
        print(f'{i+1}. {nazwy_punktow[i]} \t {punkty[i]}')
    print("___________________________")


def przerzut_kosci():
    while True:
        odp = input("Czy chcesz przerzucić kości (t/n): ")
        if odp.lower() == 't':
            return True
        elif odp.lower() == 'n':
            return False

def wstaw34jednakowe(pole, ilosc):
    liczba_wystapien = [0,0,0,0,0,0]
    for kosc in kosci:
        liczba_wystapien[kosc-1] += 1
        if ilosc in liczba_wystapien:
            punkty[pole-1] = sum(kosci)
        else:
            punkty[pole-1] = 0

def wstaw_full(pole):
    liczba_wystapien = [0,0,0,0,0,0]
    # 3 takie same i para // punkty za to to 25
    for kosc in kosci:
        liczba_wystapien[kosc-1] += 1
        if 3 in liczba_wystapien and 2 in liczba_wystapien:
            punkty[pole-1] = 25
        else:
            punkty[pole-1] = 0

def wstaw_w_liczbowym(liczba):
    liczba_punktów = 0
    for kosc in kosci:
        if kosc == liczba:
            liczba_punktów += kosc
    punkty[liczba-1] = liczba_punktów

def wstaw_maly_strit(pole): # 4 po kolei
    kosci_bez_powtorzen = list(set(kosci)) # ustawy zbiór
    kosci_bez_powtorzen.sort() # sortujemy od najmniejszej do najwiekszej 
    dlugosc_strita = 0
    for i in range(len(kosci_bez_powtorzen)-1,0,-1):
        if kosci_bez_powtorzen[i] == kosci_bez_powtorzen[i-1]:
            dlugosc_strita+=1
        else:
            dlugosc_strita = 0
        if dlugosc_strita == 3:
            punkty[pole-1] = 30
            return
    punkty[pole-1] = 0
def wstaw_duzy_strit(pole): # 5 po kolei
    kosci.sort() # sortujemy od najmniejszej do najwiekszej 
    dlugosc_strita = 0
    for i in range(1,5):
        if kosci[i-1] == kosci[i] - 1:
            dlugosc_strita+=1
        else:
            dlugosc_strita = 0
    if dlugosc_strita == 4:
        punkty[pole-1] = 40
    else:
        punkty[pole-1] = 0

def general(pole): # 5 takich samych 
    liczba_wystapien = [0,0,0,0,0,0]
    for kosc in kosci:
        liczba_wystapien[kosc-1] += 1
    if 5 in liczba_wystapien:
        punkty[pole-1] = 50
    else:
        punkty[pole-1] = 0

def wstaw_szansa(pole):
    punkty[pole-1] = sum(kosci)

def wstaw_punkty():
    pole = int(input("Gdzie chcesz wstawić punkty?: "))
    if punkty[pole-1] == '':
        if 1 <= pole <= 6:
           wstaw_w_liczbowym(pole)
        elif pole == 7:
            wstaw34jednakowe(pole, 3)
        elif pole == 8:
            wstaw34jednakowe(pole, 4)
        elif pole == 9:
            wstaw_full(pole)
        elif pole == 10:
            wstaw_duzy_strit(pole)
        elif pole == 11:
            wstaw_maly_strit(pole)
        elif pole == 12:
            general(pole)
        elif pole == 13:
            wstaw_szansa(pole)
    else:
        print("Wybrałeś już to pole, wybierz inne :)   ")
        wstaw_punkty()

def __main__():
    for tura in range(len(punkty)):
        rzut_koscmi("12345")
        pokaz_tabele()
        pokaz_kosci()
        for i in range(2):
            czy_przerzut = przerzut_kosci()
            if czy_przerzut:
                kosci_do_przerzutu = input("Wypisz numery kości, które " \
                        "chcesz przerzucić. Napisz je razem bez spacji: ")
                rzut_koscmi(kosci_do_przerzutu)
                pokaz_kosci()
            else:
                break
            pokaz_tabele()
            wstaw_punkty()
    print(f"Twój wynik to: {sum(punkty)}. Brawo!!!")

__main__()