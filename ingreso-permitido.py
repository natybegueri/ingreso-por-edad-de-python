# Paso 1 : solicitar al usuario que ingrese la edad del cliente

edad= int(input ("Por favor, ingresa tu edad:   "))

# Paso 2: Verificar sí la edad ingresada cumple con el resultado para ingresar a la discoteca

permitido = True if edad >= 18 else False #ternario

# Paso 3: Mostrar al cliente sí el usuario puede o no puede ingresar a la discoteca.

if permitido:
    print ("¡Puede ingresar a la discoteca! ")
else:
    print("Lo sentimos mucho, no puede ingresar a la discoteca siendo menor de edad")