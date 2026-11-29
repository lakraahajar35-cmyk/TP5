n=int(input("taper un nombre :"))
s=0
for i in range(1,n):
    if n % i == 0:
        s=s+i
if n==s :
        print("nombre parfait")
else : 
        print("nombre non parfait")
