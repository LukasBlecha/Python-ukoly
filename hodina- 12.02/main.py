# zpracování řady týdenních teplot
# ****************************************

# funkce pro výpočet aritmetického průměru
def prumerna_hodnota(s):
    pocet_teplot = len(s)
    soucet = 0
    i = 0
    while i < 7:
        soucet += s[i]
        i += 1
    return soucet / pocet_teplot


# hlavní tělo programu
teploty = [2.1, 3.8, 5.4, 6.7, 5.2, 3.9, -5]
teploty.append(-15)
teploty.sort()
teploty.reverse()
print(f"Průměrná teplota {teploty} : {prumerna_hodnota(teploty)}")
teploty_dalsi_tyden = [1, -2.5, -5.4]
print(f"Průměrná teplota {teploty_dalsi_tyden} : {prumerna_hodnota(teploty_dalsi_tyden)}")


# funkce pro nejnižší teplotu
def nejnizsi_teplota(s):
    minimum = s[0]
    i = 1
    while i < len(s):
        if s[i] < minimum:
            minimum = s[i]
        i += 1
    return minimum

# funkce pro počet podprůměrných dnů
def pocet_podprumernych(s, prumer):
    pocet = 0
    i = 0
    while i < len(s):
        if s[i] < prumer:
            pocet += 1
        i += 1
    return pocet

# funkce pro počet nadprůměrných dnů
def pocet_nadprumernych(s, prumer):
    pocet = 0
    i = 0
    while i < len(s):
        if s[i] > prumer:
            pocet += 1
        i += 1
    return pocet


# načtení 7 teplot od uživatele do seznamu
teploty_uzivatel = []
i = 0
while i < 7:
    t = float(input(f"Zadej {i + 1}. teplotu: "))
    teploty_uzivatel.append(t)
    i += 1

prumer_uzivatel = prumerna_hodnota(teploty_uzivatel)
print(f"Průměrná teplota {teploty_uzivatel} : {prumer_uzivatel}")
print(f"Nejnižší teplota: {nejnizsi_teplota(teploty_uzivatel)}")
print(f"Podprůměrných dnů: {pocet_podprumernych(teploty_uzivatel, prumer_uzivatel)}")
print(f"Nadprůměrných dnů: {pocet_nadprumernych(teploty_uzivatel, prumer_uzivatel)}")