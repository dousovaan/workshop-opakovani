# Wordle – LOGIKA
#
# Sem piš funkce s pravidly hry. Dostanou data a výsledek vrátí (return).
# Nepatří sem žádný input() ani print(), ty piš do wordle.py.
# Díky tomu půjdou funkce z tohohle souboru testovat.
#
# Začni krokem 1: cviceni/01_jeden_pokus.md

DELKA_SLOVA = 5
POCET_POKUSU = 6
SLOVO = "Kočka"
ZNACKY = {"spravne": "+", "jinde": "?", "neni": "-"}



 if slovo
hadani = input("Zadej slovo: ")
for i in range(len(slovo)):
    if hadani[i] == slovo[i]:
        print("S", end=" ")
    elif hadani[i] in slovo:
        print("+", end=" ")
    else:
        print("!", end=" ")