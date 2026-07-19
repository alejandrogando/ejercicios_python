#listas que no cambian, no permite modificaciones , son mas #rapidas que una lista.
#formatean String, pueden ser claves en un diccionario.

mitupla=("ale",19,7,2026)

print(mitupla[2])
# convertir tupla en lista
milista=list(mitupla)
print(milista)

#convertir lista en tupla
tulista=["pepe","ale","gaston"]
tutupla=tuple(tulista)
print(tutupla) 

#preguntar por elementos en tuplas
print("ale" in tutupla)

#metodo count cuantos elementos hay en una tupla

print(tutupla.count("ale"))

#metodo len longuitud de tupla

print(len(tutupla))

#tupla unitaria elemento mas coma 

tuplaUnitaria=("alejandro",)

#desempaquetado de tupla

tuplaDesempaquetada=("ale",16,7,1984)
nombre,dia,mes,anio = tuplaDesempaquetada
print(nombre)
print(dia)
print(mes)
print(anio)