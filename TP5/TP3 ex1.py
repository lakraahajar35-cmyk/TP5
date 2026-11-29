SRA={"P001", "P002", "P003", "P004", "P005"}
SRB={"P003", "P004", "P006", "P007"}
print(SRA)
print(SRB)
I=SRA.intersection(SRB)
print("les patients suivis par les deux serivces est",I)
E=SRA.difference(SRB)  
print("les patients suivis uniquement par la service A est",E)
F=SRB.difference(SRA)
print("les patients suivis uniquement par la service B est",F)
V=SRA.union(SRB)
print("les patients suivis par au moins un des deux sevices est",V)
H=len(V)
print("le nombre total de patient distincts est",H)