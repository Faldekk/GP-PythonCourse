def Przepis():
    print("Połóż chleb")
    print("przekrój chleb")
    print("Zjedz chleb")

Przepis()



def CS_overall(acc: float, kda :float, uu : float, hsr: float):
    return (acc + kda + uu + hsr) * 25



gracz1 = CS_overall(0.6,1.1,0.01,0.50)
print(gracz1)
import math

def obliczpotege(n, pot):
    return math.pow(n,pot)


print(obliczpotege(2,3))
x = obliczpotege(2,3)

print(x)

def czywiekszeniz20(n):
    if(n>20):
        return n > 20 

# parametr
def DogPetting(liczba_pogłaskań: int, rasa_psa: str, ilość_łap = 4):
    if czywiekszeniz20(liczba_pogłaskań):


                        print(f"Głaskałem dzisiaj mojego psa {rasa_psa} {liczba_pogłaskań} razy i bardzo go kocham. Ma {ilość_łap} łapy")
    else:
        print("idź pogłaskaj psa")

DogPetting(100,"Golden Retriever",3)
DogPetting(27, "Border Collie")
DogPetting(20, "Owczarek Niemiecki")


def silnia(n):
    if n == 0 or n == 1:
        return 1
    return n * silnia(n-1)

print(silnia(5))