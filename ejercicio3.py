def validar_producto(nombre_producto, inventario):
    if nombre_producto not in inventario:
        return False, "ERROR! el producto ingresado no esta registrado en el inventario."
    return True, "Producto válido"

def validar_stock_dispo(cantidad, stock_actual):
    try:
        cantidad_solicitada = int(cantidad)
        if cantidad_solicitada <= 0:
            return False, "ERROR! La cantida para vender debe sr mayor a 0."
        if cantidad_solicitada>stock_actual:
            return False, f"Error!! stock insuficiente. Solo quedan {stock_actual} unidades."
        return True, "Hay stock del producto."
    except ValueError:
        return False, "ERROR!! debe ingresar un número entero en la cantidad."
    
inventario = {
    "Laptop" : 10,
    "Mause" : 25,
    "Teclado" : 15
}    

print("=== VENTA DIRECTA ===")

while True:
    producto_venta=input("Ingrese un producto: ").strip().title()
    validacion, mensajito = validar_stock_dispo(producto_venta, inventario)
    if not validacion:
        print(mensajito)
        continue
    break

stock_disponible = inventario[producto_venta]

while True:
    try:
        cantidad = int(input(f"¿Cuantas unidades de {producto_venta} desea vender?: "))
        validacion, mensajito = validar_stock_dispo(cantidad, stock_disponible)
        if not validacion:
            print(mensajito)
            continue
        break
    except ValueError:
        print("Error!! deve ingresar un número entero.")

cantidad_final = int(cantidad)
inventario[producto_venta] = stock_disponible - cantidad_final
print("Venta realizada. ")
print(f"Stock actualizado de {producto_venta}: {inventario[producto_venta]} unidades.")        