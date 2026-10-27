#Crea un programa que assigni a una variable la cadena “La casa blau”, i fes que s’escrigui
#per pantalla la cadena utilitzant la notació de slices.
variable = "La casa blau"
for i in range(len(variable)):
    print(variable[:i])