R= """Patient : AhmedExamen : ECGFrequence cardiaque : 78Resultat : Normal"""
print(R)
print("le nombre de caractere est:",len(R))
print(R.count("ECG"))
print( "Normal" in R )
R1=R.replace("Normal","A vérifier")
print(R1)
ligne=R.splitlines()
print(ligne)