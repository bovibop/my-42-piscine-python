#!/usr/bin/env python3

print("Enter the first number:")
a = int(input())
print("Enter the second number:")
y = int(input())

z = a * y
print(str(a)+ " x " + str(y) + " = " + str(z))

if z == 0:
    print("The result is positive and negative.")
elif z < 0:
    print("The result is negative.")
else:
    print("The result is positive.")