patient_A=[36.8, 37.2, 37.0, 36.9] 
patient_B=[37.1, 38.0, 37.5, 37.3]
pt=patient_A+patient_B
print(pt)
moyenne=sum(pt)/len(pt)
print(" la moyenne des mesures des deux patient est",moyenne)
print(" la valeur maximal est", max(pt))
print(" la valeur minimal est",min(pt))
for i in pt :
    if i > 37.5:
        print(" les mesures superire a 37.5 est",i)
pt.sort()
print(pt) 
pt1=pt.copy()