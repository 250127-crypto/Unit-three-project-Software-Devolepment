print("Welcome to the Calculator!")
number = input("Enter a number to double: ")

#BUG: If the user types a letter instead of a number, the program crashes!
result = int(number) * 2
print("Your result is:", result)
