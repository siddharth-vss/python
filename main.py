# Check whether a number is an Armstrong number or not

num = int(input("Enter a number: "))
temp = num
length = len(str(temp))
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit ** length
    temp = temp // 10

if total == num:
    print("The number is a perfect number")
else:
    print("The number is not a perfect number")