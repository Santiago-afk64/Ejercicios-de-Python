a = int(input("Ingrese valor a:"))
b = int(input("Ingrese valor b:"))

if a > 0 and b > 0:
    Area = (b*a)/2
    print(f"El area es: {Area:.2f}")
else:
    print("Erro: Ingrese las variables correctamente")