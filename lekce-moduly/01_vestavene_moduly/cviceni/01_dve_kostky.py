# Cvičení 1 – Dvě kostky
# Doplň kód pod zadání a soubor spusť (Run).

# Hoď dvěma kostkami (každá má čísla 1 až 6) a vypiš obě čísla
#    i jejich součet. Použij randrange z modulu random.
#    Ukázka výstupu:
#
#    Padlo 3 a 5, dohromady 8.
from random import randrange

prvni = randrange(1, 7)
druha = randrange(1, 7)
print(f"Huraa je tam {prvni} a {druha}, což sečteme a je tam {prvni + druha}.")


import logika


print("Wordle")
print(f"Hádáš slovo o {logika.DELKA_SLOVA} písmenech a máš {logika.POCET_POKUSU} pokusů.")

def vypis_pokus(hadej, vysledek):
pozice = logika.vyhodnot(hadej, vysledek)

for i in pozice:
print(znacky[i], end=" ")

print()

vypis_pokus("KABAT", "KOCKA")
