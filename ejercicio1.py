def validar_nombre(valor,lista : list):
    if len (valor) < 2:
        return False, "Error!! el nombre debe tener al menos 2 caracteres."
    elif " " in valor:
        return False, "ERROR! el nombre no debe contener espacios!"
    
    for contacto in lista:
        if contacto ["nombre"] == valor:
            return False, "ERROR!! este contacto ya está registrado."
    return True, "Nombre ingresado correctamente"

def validar_telefono(telefono):
    try:
        numero_contacto=int(telefono)
        if numero_contacto<100000000 or numero_contacto >999999999:
            return False, "ERROR!! el teléfono debeb tener 9 digitos. "
        return True, "Telefono ingresado correctamnete"
    except ValueError:
        return False, "Errror! el teléfono debe tener solo números enteros."    


agenda_completa = []
print("===AGENDA TELEFÓNICA===")

for x in range (3):
    while True:
        nombre = input(f"Ingrese nombre {x+1}: ").strip()
        validacion, mensaje = validar_nombre(nombre, agenda_completa)
        if not validacion:
            print(mensaje)
            continue
        break

    while True:
        try:
            telefono = int(input(f"Ingrese número de telefono {x+1}: "))
            validacion, mensaje = validar_telefono(telefono)
            if not validacion:
                print(mensaje)
                continue
            break
        except ValueError:
            print("El teléfono debe ser númerico.")
    contacto = {
        "nombre" : nombre,
        "telefono" : telefono
    }       
    agenda_completa.append(contacto)

print("Contacto registrado con exito")    
for contactito in agenda_completa:
    print(f"{contactito["nombre"]} = {contactito["telefono"]}")