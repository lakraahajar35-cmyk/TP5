pt={"id":"P001","nom":"Ahmed","age":"25","taille":"1.75 m","poids":"70.5 kg","groupe sanguin":"O+"}
print(pt)
print(pt["nom"])
print(pt["age"])
print(pt["groupe sanguin"])
pt["poids"]=72.0
print(pt["poids"])
pt["sex"]="M"
print(pt)
del pt["taille"]
print(pt)
print(pt.keys())
print(pt.values())
for cle,valeur in pt.items():
    print(cle,":",valeur)
