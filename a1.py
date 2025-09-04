def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

def main():
    print("Welcome to CLI Calculator")
    print("Commands: add, sub, mul, div, exit")
    
    while True:
        command = input("Enter command: ").strip()
        if command == "exit":
            print("Exiting Calculator...")
            break
        if command in ["add", "sub", "mul", "div"]:
            try:
                x = float(input("Enter first number: "))
                y = float(input("Enter second number: "))
                if command == "add":
                    print("Result:", add(x, y))
                elif command == "sub":
                    print("Result:", subtract(x, y))
                elif command == "mul":
                    print("Result:", multiply(x, y))
                elif command == "div":
                    print("Result:", divide(x, y))
            except ValueError:
                print("Invalid input. Please enter numbers.")
        else:
            print("Invalid command. Try again.")

if __name__ == "__main__":
    main()
