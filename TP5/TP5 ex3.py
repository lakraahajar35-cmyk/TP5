ph=input("saisir une phrase:")
print(ph.upper())
print(ph.lower())
print(" le nombre de caractere est:",len(ph))
m=ph.split()
print("le nombre de mots est:",len(m))
voyelles="aeoiuyAEOIYU"
nb=0
for l in ph:
    if l in voyelles:
        nb=nb+1
print("le nombre de voyelles est:",nb)
for m in m:
    print(m)
long=m[0]
for mot in m:
    if len(m)>len(long):
        long=m
print("le mots le plus long est:",long)
