#!/usr/bin/env python3

print("Enter a number less than 25")
a = int(input())
if a >= 26:
    print("Error")
while a <= 25:
    print("Inside the loop, my variable is " + str(a))
    a += 1
