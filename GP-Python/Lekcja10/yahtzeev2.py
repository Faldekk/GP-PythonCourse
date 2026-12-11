import random
kosci = [2,1,3,6,4] # 5 kości
#   Grzesiek 
#      O
#     /|\
#     / \  
nazwy_punktow = ['Jedynki', 'Dwójki', 'Trójki', 'Czwórki', 'Piątki', 'Szóstki', '3 jednakowe', '4 jednakowe']

punkty = [''] * len(nazwy_punktow)

def rzuc_koscmi(numery_kosci):
    for i in numery_kosci:
        index =  int(i) - 1
        kosci[index] = random.randint(1,6)

def pokaz_kosci():
    print("___________________________")
    for i in range(len(kosci)):
        print(f'{i+1}. {kosci[i]}')
    print("***************************")

def przerzut():
    odp = input("Czy chcesz przerzucić kości (t/n)?  ")
    if odp == 't' or odp == 'T':
        return True
    else:
        return False

def pokaz_tabele():
    print("___________________________")
    for i in range(len(punkty)):
        print(f'{i+1}. {nazwy_punktow[i]}\t{punkty[i]}')
    print("___________________________")

def wstaw_wliczbe(liczba):
    liczba_punktów = 0
    for kosc in kosci:
        if kosc == liczba:
            liczba_punktów+=kosc
    punkty[liczba-1] = liczba_punktów

def wstaw_3i4_jednakowe(pole, ilosc):
    # 2 3 2 1 5 =====>  liczba_wystapien = [1,2,1,0,1,0]
    liczba_wystapien = [0,0,0,0,0,0] # ile kości mamy
    for kosc in kosci:
        liczba_wystapien[kosc-1] += 1
        if ilosc in liczba_wystapien:
            punkty[pole-1] = sum(punkty)
        else:
            punkty[pole-1] = 0

def duzyStrit(pole):
    kosci.sort()
    dl_strita = 0
    for i in range(1,5):
        if kosci[i-1] == kosci[i] -1:
            dl_strita+=1
        else:
            dl_strita = 0
    if dl_strita == 4:
        punkty[pole-1] = 40
    else: 
        punkty[pole-1] = 0


def malyStrit(pole):
    zbiorkosci = list(set(kosci))
    zbiorkosci.sort()
    dl_strita = 0
    for i in range(len(zbiorkosci)-1,0,-1):
        if zbiorkosci[i] == zbiorkosci[i-1] + 1:
            dl_strita+=1
        else:
            dl_strita = 0
        if dl_strita == 3:
            punkty[pole-1] = 30
            return 
        else: 
            punkty[pole-1] = 0

def general(pole):
    liczba_wystapien = [0,0,0,0,0,0] # ile kości mamy
    for kosc in kosci:
        liczba_wystapien[kosc-1] += 1
        if 5 in liczba_wystapien:
            punkty[pole-1] = 50
        else:
            punkty[pole-1] = 0
def full(pole):
    liczba_wystapien = [0,0,0,0,0,0] # ile kości mamy
    for kosc in kosci:
        liczba_wystapien[kosc-1] += 1
    if 3 in liczba_wystapien and 2 in liczba_wystapien:
        punkty[pole-1] = 25
    else:
        punkty[pole-1] = 0

def wstaw_punkty():
    pole = int(input("Gdzie chcesz wstawić punkty (napisz numer): "))
    if punkty[pole-1] == '':
        if 1 <= pole <= 6:
            wstaw_wliczbe(pole)
        elif pole == 7:
            wstaw_3i4_jednakowe(pole, 3)
        elif pole == 8:
            wstaw_3i4_jednakowe(pole, 4)
        elif pole == 9:
            duzyStrit(pole)
    else:
        print("Już masz za to punkty")
        wstaw_punkty()



main()