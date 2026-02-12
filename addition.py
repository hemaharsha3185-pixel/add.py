import sys

def main():
    # Check if correct number of arguments are provided
    if len(sys.argv) != 3:
        print("Error: Two numbers required.")
        sys.exit(1)
    
    try:
        num1 = float(sys.argv[1])
        num2 = float(sys.argv[2])
        result = num1 + num2
        print(f"Result: {num1} + {num2} = {result}")
    except ValueError:
        print("Error: Please provide valid numbers.")
        sys.exit(1)

if __name__ == "__main__":
    main()
    