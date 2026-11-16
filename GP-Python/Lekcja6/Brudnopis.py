wynik = [100,39,94,31,56,52] 
uczniowe = ["Alojzy", "Maurycy", "Salomea", "Gertruda", "Bożydar", "Bogumiła"]
for i in range(len(wynik)):
    if(wynik[i]>=90 and wynik[i]<=100):
        print(f"{uczniowe[i]} zdał i nie musi iść na ustny. Wynik: {wynik[i]}")
    