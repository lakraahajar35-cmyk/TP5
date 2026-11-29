eq=["ECG","IRM","Scanner","Echographe","Monitur multiparqmétrique"]
print(eq)
eq.append("Défibrillateur")
print(eq)
eq.remove(eq[2])
print(eq)
print("ECG" in eq)
for i in eq :
     if len(i) > 8:
          print(i,end=" ")
print()
print(" le nombre total d'équipement est",len(eq))
E=eq.copy()
print(E)
print("la 1ere liste est",eq)
print(" la nouvelle liste est",E)