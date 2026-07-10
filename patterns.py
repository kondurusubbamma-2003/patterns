#1.Create a Python program that prints a simple number pattern (e.g., square, triangle, or diamond) using nested loops.
for row in range(1,5): 
    for col in range(1,5):
        print("*",end=" ")
    print()
#triange
for row in range(1,6):
    for col in range(1,row+1):
        print("*",end="")
    print()
#diamond
n=5
for i in range(1,n+1):
    print(" "*(n-i),"* "*i)
for j in range(5,0,-1):
    print(" "*(n-j),"* "*j)

#2.Implement a function that takes an integer input from the user and generates the pattern based on the input size.
while True:
    try:
        size = int(input("Enter the size: "))
        if size <= 0:
            print("Please enter a positive integer.")
            continue
        break
    except ValueError:
        print("Invalid input. Please enter an integer.")

for i in range(size):
    for j in range(size):
        print("*", end=" ")
    print()

#3.Use conditional statements to handle invalid input (e.g., non-integer or negative numbers).
n = input("Enter the size: ")

if n.isdigit():
    n = int(n)

    if n > 0:
        for i in range(n):
            for j in range(n):
                print("*", end=" ")
            print()
    else:
        print("Please enter a positive number.")
else:
    print("Please enter a valid integer.")
#4.Ensure the program includes proper error handling and provides user-friendly feedback.
while True:
    text = input("Enter the size: ")

    if text.isdigit():
        n = int(text)

        if n > 0:
            break
        else:
            print("Size must be greater than 0. Please try again.")
    else:
        print("Invalid input. Please enter a positive whole number.")

for i in range(n):
    for j in range(n):
        print("*", end=" ")
    print()

