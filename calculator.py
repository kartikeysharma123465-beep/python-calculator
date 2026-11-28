# conversion factors
FACTORS = {"km_to_miles": 0.621371, "kg_to_pounds": 2.20462}

# arithmetic functions
def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b

def mod(a, b):
    return a % b

# conversion functions
def km_to_miles(km):
    return km * FACTORS["km_to_miles"]

def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def kg_to_pounds(kg):
    return kg * FACTORS["kg_to_pounds"]

# keeps asking until a valid number is entered
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Enter a valid number")

# main menu loop
def main():
    while True:
        c = input("Choose +, -, *, /, %, km, c, kg or e: ").strip().lower()

        if c == 'e':
            break

        if c == 'km':
            print("Miles:", km_to_miles(read_number("Enter km: ")))
        elif c == 'c':
            print("Fahrenheit:", celsius_to_fahrenheit(read_number("Enter Celsius: ")))
        elif c == 'kg':
            print("Pounds:", kg_to_pounds(read_number("Enter kg: ")))
        elif c in ('+', '-', '*', '/', '%'):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if c == '+':
                print("Sum:", add(a, b))
            elif c == '-':
                print("Sub:", sub(a, b))
            elif c == '*':
                print("Mul:", mul(a, b))
            elif b == 0:
                print("Cannot divide by zero")
            elif c == '/':
                print("Div:", div(a, b))
            else:
                print("Mod:", mod(a, b))
        else:
            print("Invalid operation")

if __name__ == "__main__":
    main()
