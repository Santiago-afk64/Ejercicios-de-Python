h = float(input("Ingrese el valor de la altura:"))
g = float(input("Ingrese valor de la base:"))

if h > 0 and g > 0:
    area = h * g
    print(f"El area es: {area:.2f}")
else:
    print("Error: Ingrese variables")
