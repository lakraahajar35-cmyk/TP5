eq={"ECG001": "Fonctionnel","IRM001": "En maintenance","SCN001":
"Fonctionnel","ECH001": "Hors service"}
print(eq)
print(eq["IRM001"])
eq["DDEF001"]="Fonctionnel"
print(eq)
eq["ECH001"]="En maintenance"
S=eq.pop("SCN001")
print(eq)
for cle, v in eq .items():
    if v == "Fonctionnel" :
        print(cle,v)
N=len(eq)
print("le nombre total d'équipement est:",N)
c=0
for i in eq :
    if eq[i]== 'Fonctionnel':
        c=c+1 
print("le nombre d'équipement fonctionnel est:",c)