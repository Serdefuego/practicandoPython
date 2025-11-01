lista=[]
def cargar():
    arreglo=[]
    nombre=input("ingrese nombre del empleado")
    sueldo1=int(input("ingrese sueldo"))
    sueldo2=int(input("ingrese sueldo"))
    sueldo3=int(input("ingrese sueldo"))
    tupla=(sueldo1,sueldo2,sueldo3)
    arreglo.append(nombre)
    arreglo.append(tupla)
    lista.append(arreglo)

for i in range(3):
    cargar()
    
print(lista)
    