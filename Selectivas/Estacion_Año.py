
MES = int(input("Ingrese el mes (1 a 12):"))        
DIA = int(input("Ingrese el dia:"))
EST = str 
Est = ""

if MES == 4  or  MES == 6  or  MES == 9  or  MES == 11:
    DM = 30
elif MES == 2:
    DM = 28;

if MES < 1  &  MES > 12  or  DIA < 1  or  DIA > DM:
    print("Fecha no valida")
elif (MES == 12 and DIA >= 21)  or  MES == 1  or  MES == 2  or  (MES == 3  and  DIA <= 20):
    EST = "Verano"
elif (MES == 3  and  DIA >= 21)  or  MES == 4  or  MES == 5  or  (MES == 6  and  DIA <= 20):
    EST = "Otono"
elif (MES == 6  and  DIA >= 21)  or  MES == 7  or  MES == 8  or  (MES == 9  and  DIA <= 22):
    EST = "Invierno"
else:
    EST = "Primavera"

print(f"La estacion del anio es: {EST:.2f} ")

       