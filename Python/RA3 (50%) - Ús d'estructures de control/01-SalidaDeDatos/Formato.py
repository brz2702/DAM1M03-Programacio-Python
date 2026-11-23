print("parámetro 1: {}, parámetro 2: {}, parámetro 3 {}".format("a","b","c"))
#cadena = "parámetro 1: {"a"}, parámetro 2: {"b"}, parámetro 3: {"c"}"

print("parámetro 1: {2}, parámetro 2: {0}, parámetro 3 {1}".format("a","b","c"))
#donde 0=a; 1=b; 2=c

print("parámetro 1: {0:10}, parámetro 2: {1:>5}, parámetro 3 {2}".format("a","b","c"))
#{x:y} donde x=parámetro e y=justificado a la izquierda (o a la derecha ante ">")

print("tal: {0:10.4f}".format(3.14))
#{x:y.zf} donde z=decimales mostrados
