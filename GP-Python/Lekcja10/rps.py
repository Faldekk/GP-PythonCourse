import random as r
mozliwe = ["kamien", "papier", "nozyce"]
def losuj():
    hand = r.randint(1,1000) % 3
    hand +=1
    return hand

def reka(wybor):
    wybrana = " "
    opcje  = 1 <= wybor <= 3
    if not(opcje):
        print("1-3 only")
    else:
        if(wybor == 1):
            wybrana = mozliwe[0]
        elif(wybor == 2):
            wybrana = mozliwe[1]
        else:
            wybrana = mozliwe[2]
    return wybrana

def remis(gracz, maszyna):
    if gracz == maszyna:
        print("Remis")
        return True
    return False

def kamienna(maszyna):
    if maszyna == 2:
        print("Przegrałeś :()")
    else:
        print("wygrałeś")

def papierowa(maszyna):
    if maszyna == 3:
        print("Przegrałeś :()")
    else:
        print("wygrałeś")

def nozycowa(maszyna):
    if maszyna == 1:
        print("Przegrałeś :()")
    else:
        print("wygrałeś")

def lets_go():
    print("Witaj w grze PKN")

    while True:
        grasz = input("Czy chcesz zagrać w Papier, Kamień, Nożyce (t/n): ")
        if grasz == 'n':
            break
        elif grasz != 't':
            print("Ale tak albo nie czego nie rozumiesz")            
            continue
        print("[1] Kamień")
        print("[2] Papier")
        print("[3] Nożyce")
        wybor_gracza = int(input("Podaj swój wybór: "))
        wybor_maszyny = losuj()
        if(remis(wybor_gracza, wybor_maszyny)):
            print(f"Maszyna wybrała {mozliwe[wybor_maszyny-1]}")
            continue
        else:
            if wybor_gracza == 1:
                print(f"Maszyna wybrała {mozliwe[wybor_maszyny-1]}")
                kamienna(wybor_maszyny)
                continue
            if wybor_gracza == 2:
                print(f"Maszyna wybrała {mozliwe[wybor_maszyny-1]}")
                papierowa(wybor_maszyny)
                continue
            if wybor_gracza == 3:
                print(f"Maszyna wybrała {mozliwe[wybor_maszyny-1]}")
                nozycowa(wybor_maszyny)
                continue

        


lets_go()
print("Dzięki za granie")