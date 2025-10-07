def palindromo (valor):
    texto = str(valor)
    inverso = texto [::-1] #sicling seleccionar partes de una lista 
    if texto == inverso:
        return True
    else:
        return False
    
print(palindromo(121))  # True
print(palindromo(-121)) # False
print(palindromo("ana")) # True
print(palindromo("hola")) # False
print(palindromo("")) # True
print(palindromo("Brad")) # False porque mayuscula y minuscula son diferentes. 

