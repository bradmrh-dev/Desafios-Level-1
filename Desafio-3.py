def encontrar_maximo(lista):
    if not lista:
        return None  # si la lista esta vacia. 
    maximo = lista[0]
    for numero in lista:
        if numero > maximo:
            maximo = numero
    return maximo

print(encontrar_maximo([3, 1, 4, 1, 5, 9, 2, 6, 5]))  # 9
print(encontrar_maximo([-10, -20, -3, -4]))

def encontrar_minimo(lista):
    if not lista: 
        return None
    minimo = lista[0]
    for numero in lista: 
        if numero < minimo:
            minimo = numero 
    return minimo

print(encontrar_minimo([3, 1, 4, 1, 5, 9, 2, 6, 5]))  # 1
print(encontrar_minimo([-10, -20, -3, -4]))  # -20



def longitud_cadena(cadena):
    contador = 0
    for _ in cadena:  #el _ decimos que no vamos a usar esta variable, solo que la vamos a recorrer. 
        contador += 1
    print(f"La longitud es de: {contador}")
    return contador

#print(longitud_cadena("Hola, mundo!"))  # 13
#print(longitud_cadena(""))  # 0
#print(longitud_cadena("Python"))  # 6
longitud_cadena("hola")

#Si queremos que el usuario ingrese la cadena
#cadena_usuario = input("Ingrese una cadena: ")
#longitud_cadena(cadena_usuario)
