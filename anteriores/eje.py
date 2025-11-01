def cargar():
    productos={}
    
    for i in range (3):
        productos["nombre"]=input("ingrese nombre del prodructo")
        productos["precio"]=input("ingrese el precio del producto")
    
    return(productos)

def ticket(productos):
    print(productos)

ticket()