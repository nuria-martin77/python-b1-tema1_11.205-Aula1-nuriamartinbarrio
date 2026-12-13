'''
Enunciado:
Implementa la función 'fibonacci(fibonacci_number)' que contenga el algoritmo
de Fibonacci y reciba como parámetro un valor numérico entero llamado 
'fibonacci_number'  y devuelva el valor de la serie Fibonacci en esa posición.
Asimismo, si el valor no es numérico, o es menor a cero, se debe lanzar 
una excepción ValueError("mensaje"), la cual puede incluir un mensaje que debería 
corresponder con el tipo de error durante la validación.

Parámetros:
- fibonacci_number: Número entero positivo mayor a 0 que representa la
posición en la serie Fibonacci.
'''

def fibonacci(fibonacci_number):

    if not isinstance(fibonacci_number, (int)):
        raise ValueError("El parámetro ha de ser un entero.")
    elif fibonacci_number < 0:
        raise ValueError("El número no puede ser negativo.")
    else:
        a, b = 0, 1
        for i in range(fibonacci_number):
            aux = a + b
            a = b
            b = aux
    return a
        
# Si quieres probar tu código, descomenta las siguientes líneas y ejecuta el script 
#print(fibonacci(10))