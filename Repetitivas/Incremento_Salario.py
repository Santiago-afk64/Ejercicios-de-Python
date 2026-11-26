s = float
a = int

s = 1500
a = 1
while a <= 6:
    s = s * 1.10
    print (f"Salario al finalizar el año {a:.2f}$:{s:.3f}")
    a = a + 1
print("Salario final despues de 6 años: $" + str(s)) 