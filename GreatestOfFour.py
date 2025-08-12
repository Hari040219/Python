a = int(input("Enter your 1st number: "))
b = int(input("Enter your 2nd number: "))
c = int(input("Enter your 3rd number: "))
d = int(input("Enter your 4th number: "))

if a > b and a > c and a > d:
    print("1st is the largest number")
elif b > a and b > c and b > d:
    print("2nd is the largest number")
elif c > a and c > b and c > d:
    print("3rd is the largest number")
elif d > a and d > b and d > c:
    print("4th is the largest number")
else:
    print("Some numbers are equal or all are the same")
