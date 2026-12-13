'''
Enunciado:
Crea una función llamada "count_vowels(text_chain)" que reciba como parámetro
una cadena de texto de tipo string llamada 'text_chain' y retorne el número
de vocales, ya sean mayúsculas o minúsculas, sin tilde que se encuentren en dicha 
cadena de texto.

Parámetros:
- text_chain: Este parámetro admite únicamente strings.

Ejemplo: 
    Entrada:
    count_vowels('Hello world, this is an example.')

    Salida:
    9
'''

def count_vowels(text_chain:str):
    aux = 0
    for i in text_chain:
        if i in ('aeiouAEIOU'):
            aux += 1
    return aux

# Si quieres probar tu código, descomenta las siguientes líneas y ejecuta el script 
print(count_vowels("Hello world, this is an example of how this function works."))