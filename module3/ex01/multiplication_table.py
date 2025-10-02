#!/usr/bin/env python3

print("Enter a number")
a = int(input())
multiplier = 0
while multiplier <= 9:
    result = a * multiplier 
    print(str(multiplier) + " x " + str(a) + " = " + str(result))
    multiplier += 1

