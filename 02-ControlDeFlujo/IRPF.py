"""
programa que nos dice cuanto hemos de pagar de irpf según nuestros ingresos brutos
Tramos IRPF 2023                    Total
Desde 0 a 12.450€                    19%
Desde 12.450€ a 20.199€              24%
Desde 20.200€ a 35.200€              30%
Desde 35.200€ a 60.000€              37%
Desde 60.000€ a 300.000€             45%
Más de 300.000€                      47%
Los tramos del IRPF se aplican de forma progresiva. Así, por ejemplo, una persona que cobra 22.000€ brutos al año no pagará el 30% de estos en forma de impuestos.

En este caso, haciendo un cálculo hipotético, las retenciones quedarían así:

Primer tramo, hasta 12.450 euros, pagaría el 19%, esto es, 2.365,5 euros.
Segundo tramo, de 12.450 euros a 20.199 euros, pagaría un 24% de la diferencia entre el primer y segundo tramo (22.000-12.450 = 7.750 = 1.860 euros).
Tercer tramo, de 20.200 a 35.200 euros: pagaría la diferencia entre sus ingresos (22.000€) y el límite del tramo (20.200€) = 30% de 1.800€ = 540 euros.
Total a pagar: 4.765,50 euros.
"""
bruto = -1
while bruto < 0:
    bruto = float(input("Escribe tu sueldo:\n"))
    if bruto < 0:
        print("El valor ha de ser positivo.")

if bruto < 12450:
    irpf = bruto * 0.19
elif bruto < 20199:
    irpf = 12450 * 0.19 + (bruto - 12450) * 0.24
elif bruto < 35200:
    irpf = 12450 * 0.19 + (20200 - 12450) * 0.24 + (bruto - 20199) * 0.3
elif bruto < 60000:
    irpf = 12450 * 0.19 + (20200 - 12450) * 0.24 + (35200 - 20200) * 0.3 + (bruto - 35200) * 0.37
elif bruto < 300000:
    irpf = 12450 * 0.19 + (20200 - 12450) * 0.24 + (35200 - 20200) * 0.3 + (60000 - 35200) * 0.37 + (bruto - 60000) * 0.45
elif bruto >= 300000:
    irpf = 12450 * 0.19 + (20200 - 12450) * 0.24 + (35200 - 20200) * 0.3 + (60000 - 35200) * 0.37 + (300000 - 60000) * 0.45 + (bruto - 300000) + 0.47

neto = bruto - irpf
print(f"El IRPF a pagar es igual a {irpf}€.\nEl sueldo neto es igual a {neto}€.")
