import mathlib
def main() -> None:
    print("Program starting.")
    askChoice()
    return None
def showOptions() -> None:
    print("Options:")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("0 - Exit")
    return None
def askChoice() -> int:
    while True:
        showOptions()
        choice = int(input("Your choice: "))
        if choice == 1:
            PAddend1 = float(input("Insert first addend value: "))
            PAddend2 = float(input("Insert second addend value: "))
            result = mathlib.add(PAddend1, PAddend2)
            print(f"{PAddend1} + {PAddend2} = {result}")
            print()
        elif choice == 2:
            PMinuend = float(input("Insert minuend value: "))
            PSubtrahend = float(input("Insert subtrahend value: "))
            result = mathlib.subtract(PMinuend, PSubtrahend)
            print(f"{PMinuend} - {PSubtrahend} = {result}")
            print()
        elif choice == 3:
            PMultiplicand = float(input("Insert multiplicand value: "))
            PMultiplier = float(input("Insert multiplier value: "))
            result = mathlib.multiply(PMultiplicand, PMultiplier)
            print(f"{PMultiplicand} * {PMultiplier} = {result}")
            print()
        elif choice == 4:
            PDividend = float(input("Insert dividend value: "))
            PDivisor = float(input("Insert divisor value: "))
            result = mathlib.divide(PDividend, PDivisor)
            print(f"{PDividend} / {PDivisor} = {result}")
            print()
        elif choice == 0:
            print("Exiting program.\n")
            print("Program ending.")
            break
def askValue(PPrompt: str) -> float:
    return float(input(PPrompt))
if __name__ == "__main__":
    main()