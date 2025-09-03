# given 2 ints, a and b, return True if one if them is 10 or if their sum is 10.

def makes10(a, b):
    return a == 10 or b == 10 or (a + b) == 10 

a = int(input("Enter first integer (a): "))
b = int(input("Enter second integer (b): "))
print("Result:", makes10(a, b))