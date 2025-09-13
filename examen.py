#Puede un numero x formarse usando la suma de 2 elementos de un array?
#Asumo para este enunciado, ya que no lo especifica, que tanto el array como el numero x son ingresados por un usuario

#Ejercicio 1
print("Ingrese los valores que desea guardar, para finalizar la carga escriba fin: ") #Ingreso de datos
dato = input()
array = [] #Creacion de nuestro arreglo
while dato != "fin":
    array.append(int(dato)) #Llenamos el array, suponiendo que el usuario ingresa los datos correctamente
    dato = input()
print("Cual es el resultado que sea obtener entre la suma de dos elementos?: ")
x = int(input()) #Resultado de la suma
bandera = False #Posibilidad de la suma
for i in range(len(array)): #Este primer for almacena el primer dato de comparacion
    for j in range(1,len(array),1): #Este segundo for almacena el segundo dato de comparacion, para evitar que se sume consigo mismo, comienza una posicion adelante
        suma = array[i] + array[j]
        if suma == x:
            bandera = True 
print("Es posible sumar dos elementos ingresados que den ", x, "?: ",bandera)

#Ejercicio 2
def cargaArreglo(): #Esta funcion pregunta por los valores y carga el arreglo
    dato = input(print("Ingrese los valores que desea guardar, para finalizar la carga escriba fin: "))
    array = []
    while dato != "fin":
        array.append(int(dato))
        dato = input()
    x = int(input(print("Cual es el resultado que sea obtener entre la suma de dos elementos?: ")))
    return array, x

def sumaElementos(array, x): #Esta funcion realiza la suma del enunciado
    bandera = False
    i = 0
    j = 1
    while (bandera == False) and (i < len(array)):
        while (j < len(array)):
            suma = array[i] + array[j]
            if suma == x:
                bandera = True
            j += 1
        i += 1
    return bandera

#Programa:
array, x = cargaArreglo()
resultado = sumaElementos(array, x)
print(resultado)
