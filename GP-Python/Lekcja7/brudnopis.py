# dzien = int(input("Podaj dzień: "))

# if dzien >= 1 and dzien <=5:
#     print("Dzień roboczy. Trzeba iść do szkoły")
# elif dzien == 6 or dzien ==7:
#     print("Weekend")
# else:
#     print("Liczba [1-7]")

# import random 
# liczba = 50
# lista = []
# liczba_zer = 0
# for i in range(liczba):
#     losowa = random.randint(0,10)
#     if losowa == 0:
#         liczba_zer += 1
#     if losowa != 9:
#         lista.append(losowa)
# print(lista)

# # Count() zlicza nam ilość wartości w liście
# print(lista.count(0))
# print(liczba_zer)

# if lista.count(7) > 0:
#     print("Siedem jest w liście co najmniej raz")
# else:
#     print("Nie ma siedem")
# # Z 'in' możemy sprawdzić czy coś jest w liście co najmniej raz
# if 7 in lista:
#     print("Siedem jest w liście co najmniej raz")
# else:
#     print("Nie ma siedem")

# zdanie = "W co zagrać"
# # char -> jedna literka  |||   char = 'a' 
# # zdanie_lista = ["W","o","j","a","n","k","i"]
# lista = []
# lista_samoglosek = ['a','i','o','e','u']
# zdanie = zdanie.lower()
# liczba_samogłosek = 0 # samogłoski: a,i,o,e,u
# for literka in zdanie:
#     lista.append(literka)
#     for samogloska in lista_samoglosek:
#         if literka == samogloska:
#             liczba_samogłosek+=1
#     print(lista)


# zdanie = "Harry Potter to fajna seria filmów"

# print(zdanie.lower())

# print(zdanie.upper())



Kolumna = ['1','2','3']
Wiersz = ["A", "B", "C"] 
pole = ['A','1']
def plansza(pole):
    for nr_wiersz in Wiersz:
        napis = '| '
        for nr_kolumny in Kolumna:
            if pole[0] == nr_wiersz and pole[1] == nr_kolumny:
                komorka = 'O'
            else:
                komorka = f"{nr_wiersz}{nr_kolumny}"
            napis += komorka + ' | '
        print(napis)
        print('----------------')


while(True):
    pytaj = input("Podaj pole:")
    plansza(pole)