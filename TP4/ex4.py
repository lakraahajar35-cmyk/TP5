chaine=input("taper une chaine:")
motif=("taper une motif:")
for i in range(len(chaine)-len(motif)+1):
    for j in range(len(motif)):
        if chaine[i+j]==chaine[j]:
            break
    
