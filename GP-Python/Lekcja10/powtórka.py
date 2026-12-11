import random
kosci = [2,1,3,4,6]
nazwy_pkt = ['Jedynki', 'Dwójki', 'Trójki', 'Czwórki', 'Piątki', 'Szóstki']
punkty = [''] * len(nazwy_pkt)
def rzut_koscmi(numery_kosci:str):
    for i in numery_kosci:
        index = int(i) - 1
        kosci[index] = random.randint(1,6)

def poka_kosci():
    print('____________________')
    for i in range(len(kosci)):
        print(f'{i+1}. {kosci[i]}')
    print('____________________')

def przerzucenie():
    odp = input("Czy chcesz przerzucić kości (t/n): ")
    if odp.lower() == 't':
        return True
    else:
        return False
    
def poka_punkty():
    print('____________________')
    for i in range(len(punkty)):
        print(f'{i+1}.{nazwy_pkt[i]}\t{punkty[i]}')
    print('____________________')

def wstaw_liczbe(liczba):
    liczba_pkt = 0
    for kosc in kosci:
        if kosc == liczba:
            liczba_pkt += kosc
    punkty[liczba-1] = liczba_pkt

def wstaw_pkt():
    pole = int(input('Gdzie chcesz wstawić punkty (podaj numer rubryki): '))
    if punkty[pole-1] == '':
        if 1 <= pole <= 6:
            wstaw_liczbe(pole)
    else:
        print('Wybrałeś pole, w którym już wstawiłeś punkty')
        wstaw_pkt()
                
for tura in range(len(punkty)):
    rzut_koscmi("12345")
    poka_punkty()
    poka_kosci()
    for i in range(2):
        czy_przerzut = przerzucenie()
        if czy_przerzut:
            wymiana = input("Wypisz numery kości, które chcesz przerzucić(bez spacji): ")
            rzut_koscmi(wymiana)
            poka_kosci()
        else:
            break
    poka_punkty()
    wstaw_pkt()
    poka_punkty()
print(f"Twój wynik to: {sum(punkty)}")




