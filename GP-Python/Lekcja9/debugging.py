def policz_srednia(punkty):
    suma = 0
    
    for i in range(len(punkty)):
        suma += punkty[i]
    
    srednia = suma / len(punkty)
    return srednia


wyniki = [15, 18, 20, 17, 19]

srednia = policz_srednia(wyniki)

print("Średnia liczba punktów:", srednia)