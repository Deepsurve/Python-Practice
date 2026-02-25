number =[]

for i in range(5):
    number.append(int(input("Enter the number : ")))
    
average=sum(number)/len(number)

print("The average is : ",average)
