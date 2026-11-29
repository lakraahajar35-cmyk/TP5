pt={ "P001": { "nom": "Ahmed", "age": 25, "temperature": 37.1 }, "P002": {
"nom": "Sara", "age": 30, "temperature": 36.8 }, "P003": { "nom": "Youssef",
"age": 40, "temperature": 37.5 }}
for i,g in pt.items():
    print(i,g)
print(pt["P001"]["nom"])
print(pt["P003"]["temperature"])
pt["P004"]={"nom":"aya","age":"33","temperature":38.5}
print(pt)
pt["P001"]["age"]=26
s=0
for i in pt.values():
    s=s+i["temperature"]
    m=s/len(pt)
print(" la temperature moyenne est:",m)
for i, j in pt.items():
    if j["temperature"]>37.0:
     print("les patient dont la tep est supe a 37.0 est:",i,j)
print(" le nombre total de patient est",len(pt))

