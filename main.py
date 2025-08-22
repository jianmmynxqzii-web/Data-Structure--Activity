# bitwise_operations.py

def display_menu():
    print("\n--- Bitwise Operations Menu ---")
    print("1. AND (&)")
    print("2. OR (|)")
    print("3. XOR (^)")
    print("4. NOT (~)")
    print("5. Left Shift (<<)")
    print("6. Right Shift (>>)")
    print("0. Exit")

def to_binary(n):
    return bin(n) if n >= 0 else "-0b" + bin(n)[3:]

def main():
    while True:
        display_menu()
        choice = input("Choose an operation (0-6): ")

        if choice == '0':
            print("Exiting program.")
            break

        if choice in ['1', '2', '3']:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))
            if choice == '1':
                result = a & b
                op = '&'
            elif choice == '2':
                result = a | b
                op = '|'
            else:
                result = a ^ b
                op = '^'
            print(f"\n{a} {op} {b} = {result}")
            print(f"Binary: {to_binary(a)} {op} {to_binary(b)} = {to_binary(result)}")

        elif choice == '4':
            a = int(input("Enter integer: "))
            result = ~a
            print(f"\n~{a} = {result}")
            print(f"Binary: ~{to_binary(a)} = {to_binary(result)}")

        elif choice == '5':
            a = int(input("Enter integer: "))
            shift = int(input("Enter shift amount: "))
            result = a << shift
            print(f"\n{a} << {shift} = {result}")
            print(f"Binary: {to_binary(a)} << {shift} = {to_binary(result)}")

        elif choice == '6':
            a = int(input("Enter integer: "))
            shift = int(input("Enter shift amount: "))
            result = a >> shift
            print(f"\n{a} >> {shift} = {result}")
            print(f"Binary: {to_binary(a)} >> {shift} = {to_binary(result)}")

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
