N1 = float(input("Ingrese nota parcial 1:"))
N2 = float(input("Ingrese nota parcial 2:"))
N3 = float(input("Ingrese nota parcial 3:"))

while N1 < 0 and N1 > 10:
    print("La nota no puede menor que 0 ni mayor a 10")
    print("Ingrese nota parcial 1:")
while N2 < 0 and N2 > 10:
    print("La nota no puede menor que 0 ni mayor a 10")
    print("Ingrese nota parcial 2:")
while N3 < 0 and N3 > 10:
    print("La nota no puede menor que 0 ni mayor a 10")
    print("Ingrese nota parcial 3:")

P = (N1*0.30) + (N2*0.30) + (N3*0.40)
if P >= 7:
 print(f"El estudiante aprueba y su promedio es: {P:.2f}")
else:
 print(f"El estudiante no aprueba y su promedio es:{P:.2f}")