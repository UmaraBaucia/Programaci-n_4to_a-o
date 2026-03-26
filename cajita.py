print("Valores para la cajita")

L= float(input("Largo del carton:"))
A= float(input("Ancho del carton:"))
h=1
# v= L*A*h
v=(L-2*h)*(A-2*h)*h
vmax=0 

while vmax<v:
    vmax=v
    h=h+1
    v=(L-2*h)*(A-2*h)*h
    
print("La altura maxima es de:",h)
print("El volumen maximo es de:",v)