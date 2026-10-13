# programa en python.Dadas 3 variables que representan, total hipoteca,
# interés, aportación inicial, años de hipoteca. simule los pagos mensuales,
# cuanto se paga de intereses y cuanto se amortiza cada mes del total
# pedido en la hipoteca ( total hipoteca - aportación inicial ).
#
# total_vivienda: precio/importe total de la hipoteca.
# interes_anual: interés anual, por ejemplo 3.5 para un 3,5 %.
# aportacion_inicial: dinero aportado inicialmente.
# años: duración de la hipoteca.
# El capital realmente financiado será:
#
# total_vivienda - aportacion_inicial
#
# Suponemos que todas las cuotas son iguales

cabecera1 = "="*80 + "\nSIMULACIÓN DE HIPOTECA\n" + "="*80 + "\n"
cabecera2 = "\n\n" + "-"*80 + "\n{:5}{:>13}{:>15}{:>17}{:>19}\n".format("Mes","Cuota","Intereses","Amotrización","Saldo Pendiente") + "-"*80
datos2 = ""
total_hipoteca = ""
interes_anual = ""
aportacion_inicial = ""
años_hipoteca = ""
"""
total_hipoteca = 250000
interes = 3.5
aportacion_inicial = 700000
años_hipoteca = 15
"""
while not total_hipoteca.isdigit():
    total_hipoteca = input("Precio total: ")
    if not total_hipoteca.isdigit():
        print("Has de ingresar una cantidad.")
total_hipoteca = float(total_hipoteca)

while not interes_anual.isdigit():
    interes_anual = input("Interés anual (en tanto por ciento): ")
    if not interes_anual.isdigit():
        print("Has de ingresar una cantidad.")
interes_anual = float(interes_anual)

while not aportacion_inicial.isdigit():
    aportacion_inicial = input("Aportación inicial: ")
    if not aportacion_inicial.isdigit():
        print("Has de ingresar una cantidad.")
aportacion_inicial = float(aportacion_inicial)

while not años_hipoteca.isdigit():
    años_hipoteca = input("Duración (en años): ")
    if not años_hipoteca.isdigit():
        print("Has de ingresar una cantidad.")
años_hipoteca = int(años_hipoteca)

saldo_pendiente = total_hipoteca - aportacion_inicial
cuotas = años_hipoteca * 12
if interes_anual == 0:
    cuota_mensual = saldo_pendiente/cuotas
else:
    cuota_mensual = saldo_pendiente * (interes_anual / 1200) / (1 - (1 + interes_anual / 1200) ** (años_hipoteca * -12))
datos1 = "Precio total:".ljust(23) + "{:,.2f} €\n".format(total_hipoteca) + "Aportación inicial:".ljust(23) + "{:,.2f} €\n".format(aportacion_inicial) + "Capital hipotecado:".ljust(23) + "{:,.2f} €\n".format(saldo_pendiente) + "Interés anual:".ljust(23) + "{:,.2f} %\n".format(interes_anual) + "Duración:".ljust(23) + f"{años_hipoteca} años\n" + "Número de cuotas".ljust(23) + f"{cuotas}\n" + "Cuota mensual:".ljust(23) + "{:,.2f} €".format(cuota_mensual)
total_amortizado = 0
total_intereses = 0

for i in range (cuotas):
    interes_mensual = interes_anual / 1200 * saldo_pendiente
    amortizacion = cuota_mensual - interes_mensual
    saldo_pendiente -= amortizacion
    total_amortizado += amortizacion
    total_intereses += interes_mensual
    datos2 += "\n{:5}{:>13,.2f}{:>15,.2f}{:>17,.2f}{:>19,.2f}".format(i + 1, cuota_mensual, interes_mensual, amortizacion, saldo_pendiente)

pie = "\n" + "-"*80 + "\n{:24}{:,.2f} €".format("Total pagado en cuotas:",cuota_mensual*cuotas) + "\n{:24}{:,.2f} €".format("Total de intereses:",total_intereses) + "\n{:24}{:,.2f} €".format("Total amortizado:",total_amortizado) + "\n{:24}{:,.2f} €".format("Capital inicial:", total_hipoteca - aportacion_inicial)
print(cabecera1 + datos1 + cabecera2 + datos2 + pie)