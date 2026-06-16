def validar_alumno(nombre,notas):
    if nombre not in notas:
        return False, "ERROR! Alumno no encontrado."
    return True, "Alumno encontrado con éxito."

notas = {
    "Pedro": 5.5,
    "María" : 6.2,
    "Juan" : 4.8,
    "Ana" : 7.0
}

print("=== CONSULTA DE NOTAS ===")

while True:
    nombre = input("Ingrese nombre: ").strip()
    validacion, mensaje = validar_alumno(nombre,notas)

    if not validacion:
        print(mensaje)
        continue
    break    
nota_final = notas[nombre]
print(f"La nota de {nombre} es { nota_final}")
if nota_final >=4.0:
    print("APROBADO!!")
else:
    print("REPROBDO :c")    