import math

def concat(a,b):
    return str(a) + str(b)

NUM = int(input("Ingrese un numero entero decimal no negativo:"))
RES = 0
BIN = str
while NUM < 0:

    print("El numero debe ser no negativo")
    print("Ingrese un numero entero decimal no negativo:")
    num = int(input())
        
BIN = ""
if NUM == 0:
    BIN = "0"
else:
    while NUM > 0:
        RES = NUM % 2
        BIN = str(RES) + BIN
        NUM = NUM // 2
         
print(f"Representación binaria: {BIN:.2f}")