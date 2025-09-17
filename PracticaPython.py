num1 = int(input("Introduce el primer numero: "))
num2 = int(input("Introduce el segundo numero: "))

if(num1 <= num2):
    lowest = num1
else:
    lowest = num2
print("El numero menor es: " + str(lowest))
