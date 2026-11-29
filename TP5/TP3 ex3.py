GRA={"Python", "C", "SQL", "Git"}
GRB={"Python", "Java", "SQL", "Linux"}
I=GRA.intersection(GRB)
print("les identifiants unique sont",I)
H=GRA.difference(GRB)
print("les competences propres au groupe A sont",H)
M=GRB.difference(GRA)
print("les competences propres au groupe B",M)
U=GRA.union(GRB)
print("les competences disponibles sont",U)
