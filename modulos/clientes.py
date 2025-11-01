def perfil_cliente(nombre, apellido, **otra_info):
    "construye un diccionario"
    cliente = {}
    cliente["nombre"] = nombre
    cliente["apellido"] = apellido
    for clave, valor in otra_info.items():
        cliente[clave] = valor
    return cliente


usuario = perfil_cliente("jose", "meza", domicilio="junin 123", telefono="5555")
print(usuario)

usuario2 = perfil_cliente("maria", "sosa", telefono="45648", profesion="programadora")
print(usuario2)