f=[72,75,80,78,85,90,76,82]
print(f)
f.append(95)
print(f)
f.sort()
print(f)
f.sort(reverse=True)
print(f)
print(f.count(80))
print(90 in f)
fr=[]
for f in f:
    if f > 80 :
        fr.append(f)
print(fr)
moyenne=sum(fr)/len(fr)
print("la moyenne est",moyenne)