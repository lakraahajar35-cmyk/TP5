pt=("P001", "Ahmed", 25, 1.75, 70.5) 
print(pt)
print("identifiantest est", pt[0])
print("le nom du patient est",pt[1])
print(" l'age est",pt[2])
print("sa taille est",pt[3],"son poids est",pt[4])
print("le nombre du tuple est",len(pt))
print( "Ahmed" in pt )
pt[2]=30
print(pt)# une erreur est apparait car le tuple est une structure de donnes qui ne puet pas modifies ses elements apres la creation