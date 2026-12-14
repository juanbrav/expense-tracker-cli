gastos = []

def agregar_gasto(monto, categoria):
    gasto = {"monto": monto, "categoria": categoria}
    gastos.append(gasto)

def listar_gastos():
    for gasto in gastos:
        print(gasto["categoria"], "-", gasto["monto"])

agregar_gasto(20000, "comida")
agregar_gasto(5000, "transporte")
listar_gastos()
