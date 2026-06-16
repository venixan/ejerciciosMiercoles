def validar_numero(numero):
    try: 
        numerito= int(numero)
        return True, numerito
    except ValueError:
        return False, "ERROR debe ingresar un número entero válido"
    
numeros = []

print("PROMEDIO DE NÚMEROS")

for x in range(5):
    while True:
        try:
            numerote= int(input(f"Ingrese un número {x+1}: "))
            validacion, resultado = validar_numero(numerote)
            if not validacion:
                print(resultado)
                continue
            numeros.append(resultado) 
            break 
        except ValueError:
            print("ERROR!! debe ingresar un número emtero")      
            
suma_total = sum(numeros)
cantidad_numeros = len(numeros)
promedio = suma_total / cantidad_numeros 

print("--- Resultados ---")
print(f"Lista completa: {numeros}")
print(f"Suma total: {suma_total}")
print(f"Promedio: {promedio}")