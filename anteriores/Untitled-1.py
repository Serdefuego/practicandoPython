almacen=[]

def cargar():
    sub=[]
    producto=input("ingrese nombre del producto")
    precio=float(input("ingrese valor del producto"))
    sub.append(producto)
    sub.append(precio)
    almacen.append(sub)
    sub.clear
    menu()
    
    
        
def mostrar(almacen):
    print("estos son los productos en la lista del almacen")
    for i in range (len(almacen)):
        print(almacen[i])
  
    
def mayor(almacen):
    mayor=almacen[0][0]
    for i in range(len(almacen)-1):
        for x in range(almacen[i]-1):
            if almacen[x][1]>mayor:
                almacen[x][1]=mayor
            
        print("el producto mas caro es ",mayor)
    menu()

def menor():
    print("menor")
    menu()
    
            

def menu():
    opccion=int(input("ingrese numero de opccion\n1 cargar\n2 imprimir \n3 mayor\n4 menor\n"))            
    match opccion:
     case 1:
        cargar()
     case 2:
        mostrar(almacen)
     case 3:
        mayor(almacen)
     case 4:
       menor()

menu()

