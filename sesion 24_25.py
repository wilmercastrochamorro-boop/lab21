#Parte 1
num1= int(input("Ingrese un numero: "))
num2= int(input("Ingrese otro numero: "))   
#Realizar las operaciones
print("La suma de los numeros es: ", num1 + num2)
print("La resta de los numeros es: ", num1 - num2)
print("La multiplicacion de los numeros es: ", num1 * num2)
print("La division de los numeros es: ", num1 / num2)

nombre=input("Ingrese una cadena de texto: ")
edad = int(input("Ingresa tu edad: "))
ciudad = input(("Ingresa tu cuidad"))
#Condicional
if edad >= 18:
    print(f"HOla{nombre} puedes votar en la cuidad de {ciudad}")
else:
    print(f"HOla{nombre} aun no puedes votar en la cuidad de {ciudad}")

#Bucle for que calcule los cuadros de una lista
numeros = [4,3,9,12,15,2,1]
for i in numeros:
    print(f"El cuadrado de {i} es {i**2}")

#Bucle whilw que se detenga cuando se introduzca el '0'
entrada =""
while entrada != "0":
    entrada=input("Introduzca una palabra y vea la cantidad de letras: ")
    print(f"La palabra {entrada} tiene {len(entrada)} letras")

#Lista de equipos de futbol
equipos = ['Real Madrid','Bayern Munich','Chelsea', 'Manchester City','Junior']
for i in equipos:
    #Mostrar equipos de la lista
    print(i)

#Diccionario almacenar las cuidades de mis equipos
ciudades ={
    "Real Madrid":"Madrid",
    "Bayern Munich":"Munich",
    "Chelsea":"Londres",
    "Machester City":"Machester",
    "Junior":"Barranquilla"
}

#agregar elementos a la lista 
nuevo_equipo = input("Ingresa un club de futbol")
equipos.append(nuevo_equipo)

#Agregar elemento al diccionario
ciudad = input("Ingresa la cuidad donde juega el club: ")
ciudades[nuevo_equipo]=ciudad
print(equipos)
print(ciudades) 
