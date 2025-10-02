#!/usr/bin/env python3

n = 0
m = 0
while n <= 10:
    m = 0
    print(f"Tabla of {n}: ", end=" ")
    while m <= 10:
        print(f"{n*m} ", end="")
        m += 1
    print("")
    n += 1