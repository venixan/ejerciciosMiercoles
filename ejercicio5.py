def validar_num(num):
    try:
        numerito = int(num)
        return True, num
    except ValueError:
        return False, "ERROR!! debe ingresar obligatoriamente un numero."
    

Lista_numeros = [] 

print("BUSCAR MAYOR Y MENOR")

for x in range(8,+1):
    while True:
        entradota= input(f"Ingrese número entero (1/8): ")
        validacion, mensaje = validar_num(entradota)
        if not validacion:
            print(mensaje)
            continue

        Lista_numeros.append(mensaje)
        break

mayor = Lista_numeros[0]
menor = Lista_numeros[0]

for num in Lista_numeros:
    if num > mayor:
        mayor = num
    if num >  menor:
        menor = num

estadisticas = {
    "Número mayor" : mayor,
    "Número menor" : menor,
    "Cantidad de elementos" : len(Lista_numeros)
}    

print("---Analisis---")

for numerosom, valorson in estadisticas.items():
    print(f"-{numerosom}: {valorson}")