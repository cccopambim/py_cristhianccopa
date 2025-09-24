'''
crea un programa en python que pida adivinar unnuemro secreo 8ejemplo el 7).
el programa seguira pidiendo al ususario que adicine hasta que acierte
al cliente poner mensajes de el numeor ingresadoo el mayor al adivinado sino el numero ingresado s menor al adivinado
'''
numero_secreto = 8

numeroporadivinar = int(input("adivina el nhuemor secreto (entre el1 y el 10 )"))

while True:
    numeroporadivinar = int(input("adivina el nhuemor secreto (entre el1 y el 10 )"))
    if numeroporadivinar == numero_secreto:
        print("¡Has adivinado el número secreto!")
        break
    else:
        if numeroporadivinar > numero_secreto:
            print("el nuemor ingresado es mayor l numeor secreto")
        else:
            print("el nuemor ingresado es menor l numeor secreto")
#        print("No has acertado, intenta de nuevo.")