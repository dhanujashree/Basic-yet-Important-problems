a=int(input("Enter the number1:"))
b=int(input("Enter the Number2:"))
while(b!=0):
    a,b=b,a%b
gcd=a
print(gcd)



#Euclidean algorithm
"""Keep dividing the bigger number by the smaller number.

Replace the bigger with the smaller, and the smaller with the remainder.

Repeat until remainder is zero."""