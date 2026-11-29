ch=input( " taper une chaine de caractere: ")
RT=""
i=0
while i < len(ch):
    nb=1 
    for c in ch[i+1::]:
        if ch[i]!=c :
           break
        nb=nb+1
    RT=RT+ch[i]+str(nb)
    i=i+nb
print(RT) 

    