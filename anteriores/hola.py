
    
cantfamilias = int(input("ingrese cantidad de familias "))
familia= []

hijos=[]

for i in range (cantfamilias):

    padre=input("ingrese nombre del padre")
    madre=input("ingrese nombre de madre")
    familia.append([padre,madre])
    
for i in range (cantfamilias):
    canthijos = int(input("ingrese cantidad de hijos "))
    for x in range(canthijos):
        hijo=input("ingrese el nombre de la criatura")
        hijos.append([hijo])
 

print(familia)
print(hijos)