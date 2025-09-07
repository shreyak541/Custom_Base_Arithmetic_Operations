def to_decimal(num_str, base):
    return int(num_str, base)

def from_decimal(num, base):
    if num == 0:
        return "0"
    digits = []
    is_negative = num < 0
    num = abs(num)

    while num > 0:
        remainder = num % base
        if remainder >= 10:
            digits.append(chr(ord('A') + remainder - 10))
        else:
            digits.append(str(remainder))
        num //= base

    if is_negative:
        digits.append("-")
    return "".join(reversed(digits))

print("              Custom Base Arithmetic Operations             ")
print("------------------------------------------------------------")

num1 = input("\nEnter first number: ")
num2 = input("Enter second number: ")
base = int(input("Enter the base (2-36): "))

operation = input("Choose operation (+, -, *, /): ")

while operation not in ["+", "-", "*", "/"]:
    operation = input("Invalid operation! Please enter one of (+, -, *, /): ")
    
# Convert inputs to decimal
dec1 = to_decimal(num1, base)
dec2 = to_decimal(num2, base)

# Perform operation in decimal
if operation == "+":
    result_dec = dec1 + dec2
elif operation == "-":
    result_dec = dec1 - dec2
elif operation == "*":
    result_dec = dec1 * dec2
elif operation == "/":
    if dec2 == 0:
        raise ZeroDivisionError("Division by zero is not allowed.")
    result_dec = dec1 // dec2  
else:
    raise ValueError("Invalid operation.")

# Convert back to custom base
result = from_decimal(result_dec, base)

print(f"\nResult in base {base}: {result}")
