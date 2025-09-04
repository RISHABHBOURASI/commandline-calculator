import argparse

parser = argparse.ArgumentParser(description="Command-Line Calculator")
parser.add_argument("operation", choices=["add", "sub", "mul", "div"], help="Operation")
parser.add_argument("x", type=float, help="First number")
parser.add_argument("y", type=float, help="Second number")
args = parser.parse_args()

if args.operation == "add":
    print(args.x + args.y)
elif args.operation == "sub":
    print(args.x - args.y)
elif args.operation == "mul":
    print(args.x * args.y)
elif args.operation == "div":
    if args.y == 0:
        print("Error: Division by zero")
    else:
        print(args.x / args.y)
