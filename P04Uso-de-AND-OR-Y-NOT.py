# America Camargo Arevalo
edad = int(input("Ingresa tu edad: "))
tiene_credencial = input("¿Tienes credencial? (si/no): ")
llueve = input("¿Está lloviendo? (si/no): ")

if edad >= 18 and tiene_credencial == "si":
    print("Puedes entrar al evento")
else:
    print("No puedes entrar al evento")

if llueve == "si" or edad < 18:
    print("Debes quedarte en casa")
else:
    print("Puedes salir")

if not llueve == "si":
    print("No está lloviendo")
else:
    print("Sí está lloviendo")