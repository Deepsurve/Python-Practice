a=int(input("Enter the first number : "))
b=int(input("Enter the second number : "))
c=int(input("Enter the third number : "))

if a >= b and a >= c:
    print("The Largest Number IS : ",a)
elif b >= a and b >= c:
    print("The Largest Number Is : ",b)
else:
    print("THe Largest Number Is : ",c)
