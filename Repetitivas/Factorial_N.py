
n = int(input("Ingrese un numero entero:"))
f = str
if n < 0:
    print("No existe factorial para numeros negativos")
else:
    x = n
    f = 1
    while x >= 1:
        f = f * x
        x = x - 1
    print(f"El factorial del numero es: {f:.2f}")