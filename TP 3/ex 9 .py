ch=input("taper une cdhaine de caractere:")
inv=""
for i in ch :
    inv=i+inv
if ch==inv:
     print("palindrome")
else :
      print("non palindrome")
