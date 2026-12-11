# stwórzcie program, który pobiera od użytkownika hasło i jeśli
# nie zgadnie pyta go ponownie, aż do skutku

haslo = "skimask"

phaslo = input('Podaj hasło: ')
while phaslo != haslo:
    print("złe hasło")
    phaslo = input('Podaj hasło: ')

print("Zalogowano")