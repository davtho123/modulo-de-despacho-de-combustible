#Inicio del programa


#Tiitulo del programa
print("CENTRO DE EXPENDIO DE COMBUSTIBLE NACIONAL")
print("================================================")
print("módulo de Despacho de combustible")
print("")

#Establecer varibles
volumen=0
precio=0
unidad=0
monto=0


#Captura de los valores
Volumen=float (input("Introduzca el Volumen de Combustible a comprar:"))
precio=float(input("Introduzca el precio del combustible en Litros:"))
print("")
print("Introduzca la Unidad en que Desea comprar")
print("--------------------------------------------------------")
print("L - Litros")
print("G - Galones")
print("--------------------------------------------------------")
print("")

unidad=input("Especifique Aqui:").upper()

#Calculos y los procesos
if  unidad == "L":
    monto=(volumen*precio)
else:
    monto=(volumen*4.54609)*(precio)
monto= round(monto,2)
#retorno de resultado
print("El monto a Pagar por la Compra de Combustible es de B/.",monto)
print("")

#fin del programa
print("Fin del programa")

