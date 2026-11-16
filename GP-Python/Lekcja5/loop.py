koszty = [12.3,413,21,31,81.6]

print(f"Największy koszt równa się {max(koszty)}")
print(f"Najmniejszy koszt równa się {min(koszty)}")
print(f"Ile za to wszystko: {sum(koszty)}")

# for <nazwa zmiennej> in <lista> albo <range()>

rzeczy = ["jajecznica", "Minecraft", "Wojanki","Naleśniki", "Piłka", "Nie wiem"]
for nalesniki in rzeczy:
    print(f"W plecaku mam: {nalesniki}")