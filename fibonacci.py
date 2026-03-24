def fibonacci(n):
    a, b = 0, 1
    serie = []
    for _ in range(n):
        serie.append(a)
        a, b = b, a + b
    return serie

# Ejemplo: primeros 10 números
n_terminos = 10
print(f"Serie Fibonacci ({n_terminos} términos): {fibonacci(n_terminos)}")
