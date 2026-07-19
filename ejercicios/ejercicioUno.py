#Pedir 10 numeros y mostrar el mayor
print("Ing")
cont = 0
aux = 0
while cont < 10 :
    num =int( input())
    if num > aux:
        aux = num        
    cont+=1
    
print("may="+ str(aux))
