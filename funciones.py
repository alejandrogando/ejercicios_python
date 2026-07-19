num = 5
num1 = 2
def suma (num,num1):
    sum = num + num1
    return sum
def resta (num,num1):
    res = num - num1
    return res
def multiplicacion (num,num1):
    mul = num * num1
    return mul
def division (num,num1):
    div = num / num1
    return float(div)

print("la suma es:" + str(suma(num,num1)))
print("la resta es:"+  str(resta(num,num1)))
print("la multiplicacion es:"+  str(multiplicacion(num,num1)))
print("La division es"+  str(division(num,num1)))

