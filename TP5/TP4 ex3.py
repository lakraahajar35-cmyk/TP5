cst= {"temperature": 37.2, "frequence_cardiaque": 78, "frequence_respiratoire": 16,
"saturation_oxygene": 98}
print(cst)
print(cst["temperature"])
cst["frequence_cardiaque"]=82
print(cst)
cst["pression_arterielle"]=100
print(cst)
for cle , valeur in cst.items():
    print(cle,":",valeur)
s=0
for valeur in cst.values():
    s=s+valeur
    m=s/len(cst)
print("la moyenne des valeurs nimérique du dic est",m)
cst1=[]
for cle in cst.keys():
    cst1.append(cle)
print(cst1)
