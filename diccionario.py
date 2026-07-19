# clave : valor 
miDiccionario={"Alemania":"Berlin","Italia":"Roma","Argentina":"Buenos Aires"}
print(miDiccionario)

#agregar
miDiccionario["Reino Unido"]="Londres"
print(miDiccionario)

#borrar

del miDiccionario ["Reino Unido"]

print(miDiccionario)

#utilizar tupla para asignar clave
miTupla=["España","Francia","Reino Unido","Alemania"]
miDiccionarioUno={miTupla[0]:"Madrid",miTupla[1]:"Paris",miTupla[2]:"Berlin"}

print(miDiccionarioUno)

diccionario={23:"Jordan","Nombre":"Michael","Equipo":"Chicago","Anillos":{"Temporadas":[1991,1992,1993,1996,1997,1998]}}

print(diccionario)

print(diccionario["Equipo"])
print(diccionario["Anillos"])

#metodos keys,value,len

print(diccionario.keys())
print(diccionario.values())
print(len(diccionario))


                  