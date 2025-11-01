def hacerpizza(porciones,*toppings):
    "mostrar la lista de ingredientes que sera solicitado"
    print(toppings)
    print("resumen del pedido")
    for topping in toppings:
        print("- ",topping)
#
hacerpizza("peperoni")
hacerpizza("morones","jamon")
hacerpizza("huevo","rucula","mozzarella")

