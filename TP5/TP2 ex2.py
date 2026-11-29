R=("ECG001", "Patient A", 78, "Normal")
identifiant,patient,fr,resultat=R
print(identifiant)
print(patient)
print(fr)
print(resultat)
identifiant,patient=patient,identifiant
print(identifiant)
print(patient)
tuple1=(identifiant,fr,resultat)
print(tuple1)
date=("26/11/2026",)
tuple2=tuple1 + date
print(tuple2)