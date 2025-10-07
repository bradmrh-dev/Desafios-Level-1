def eliminar_duplicados(lista):
    conjunto_unico = set(lista) #set elimana duplicados pero en desorden
    lista_unica = list(conjunto_unico)
    return lista_unica

print(eliminar_duplicados([1, 2, 2, 3, 4, 4, 5]))

print(eliminar_duplicados(['a', 'b', 'a', 'c', 'b']))

print(eliminar_duplicados([1, 'a', 2, 'b', 1, 'a']))

print(eliminar_duplicados([]))

print(eliminar_duplicados([1, 1, 1, 1, 1]))

"""
# Solución alternativa que mantiene el orden original de los elementos dada por IA
def eliminar_duplicados(lista):
    lista_unica = []
    for elemento in lista:
        if elemento not in lista_unica:  # solo lo agregamos si no está aún
            lista_unica.append(elemento)
    return lista_unica
"""



