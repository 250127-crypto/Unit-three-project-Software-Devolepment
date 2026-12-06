print("Welcome to the Calculator!")
number = input("Enter a number to double: ")

#BUG: If the user types a letter instead of a number, the program crashes!
result = number + number
print("Your result is:", result)

# test 2