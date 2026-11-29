ap1=(72, 75, 78, 80)
ap2=(74, 76, 79, 82)
print(ap1 == ap2)
print(ap1 > ap2)
print(ap1 < ap2 )
ap= ap1+ap2
print(ap)
print("ap1:",ap1)
print("ap2:",ap2)
m1=sum(ap1)/len(ap1)
print(" la moyenne de appareil1 est",m1)
m2=sum(ap2)/len(ap2)
print(" la moyenne de appareil2 est",m2)
if m1>m2:
    print(" appareil possede la moyenne la plus elvee est ap1")
else:
    print(" appareil possede la moyenne la plus elveee est ap2")