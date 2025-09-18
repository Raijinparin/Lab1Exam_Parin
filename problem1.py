import math

def lcm(a,b):
    return abs(a*b) // math.gcd(a,b)
try:
    x = int(input("Enter fist number:"))
    y = int(input("Enter second number:"))
    print("The L.C.M. of", x,"and", y,"is", lcm(x,y))
except ValueError:
    print("Invalid input! Please enter integer values only.")