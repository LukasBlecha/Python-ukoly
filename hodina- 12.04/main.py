
znamky = [5,2,1,3,2,4,3,1,2]         # seznam známek

print(znamky)

#  znamky.remove(5)
#  print(znamky)

while 5 in znamky:
    znamky.remove(5)
print(znamky)
# pročištění seznamu pomocí přímého algoritmu FRONTA
znamky = [5,2,1,3,2,4,3,1,2,1,5]
print(znamky)
pocet_prvku = len(znamky)
i = 1
while i <= pocet_prvku:
    vybrany_prvek = znamky.pop(0)        # odebere prvek ze začátku seznamu
    if vybrany_prvek != 5:
        znamky.append(vybrany_prvek)     # pokud to nebyla 5, tak hodím na konec fronty
    i += 1
print(znamky)
print()

# pročištění seznamu pomocí přímého algoritmu FRONTA
znamky = [5,2,1,3,2,4,3,1,2,1,5]
i = 0   # nastavení na 1. index
while i < len(znamky):
    if znamky[i] == 5:
        znamky.pop(i)
    i += 1        
print(znamky)
