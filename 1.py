#1- binary to decimal
import math
binary = input("Enter a binary number: ")
# Try converting the binary to decimal
try:
    decimal = int(binary, 2)  # Converts binary string to decimal
    square_root = math.sqrt(decimal)
    print("Decimal:", decimal)
    print("Square root:", square_root)
except ValueError:
    print("Invalid input! Please enter a binary number containing only 0s and 1s.")