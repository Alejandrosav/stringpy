# Cadena ---> Secuancia de caracteres

nombre = input("Ingresa tu nombre : ")
apellidos = input("Ingresa tus apellidos: ")

print(f"Hola {nombre} {apellidos}, mucho gusto!")

lugar = input("Ingresa tu lugar de origen: ")
tiempo = int(input("Cuantos anios has vivido ahi: "))

#concatenacion
descripcion = "No conozco " + lugar + " seria bonito visitarlo que has vivido" + str(tiempo) + "anios"
texto2 = f"No conozco {lugar} seria bonito visitarlo porque has vivido {tiempo}, anios"

print("Nombre: ", nombre)
print("pellido : ",apellidos)
print(descripcion)

print(nombre[0])
print(nombre[1])
print(nombre[2])

tamanio = len(nombre)
print("Tamanio del nombre: ", tamanio)
print(nombre[tamanio-1]) #nombre[len(nombre)-1]
print(nombre[0:3]) # primeros 3 caracteres
# nombre[3:]
print(nombre[3:len(nombre)]) # apartir del cuarto caracter
# nombre[3:]
print(nombre[2:5])

#for (Int i = 0; i < lugar,lenght(); i++)
for i in range(0, len (nombre)):
    print(nombre[i])


for i in nombre:
    print(i)


for i in range(len(nombre)-1,-1):
    print(nombre[i])

    print()

for i in nombre:
    print(i, end="-")

print()

for i in range(len(nombre)-1,-1,-1):
    print(nombre[i], end=",")
