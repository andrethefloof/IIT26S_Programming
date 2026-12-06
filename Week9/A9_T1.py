########################################################
# Task A9_T1
# Developer Ene Vlad Andrei
# Date 2026-12-04
########################################################
def main():
    print("Program starting.")
    sumfloats()
    print("Program ending.")
def insertfloating():
    Value = input("Insert a floating-point value (0 to stop): ")
    try:
        num = float(Value)
        return num
    except ValueError:
        print("Error! '{}' couldn't be converted to float.".format(Value))
        return None
def sumfloats():
    total = 0.0
    while True:
        num = insertfloating()
        if num is None:
            continue
        if num == 0:
            break
        total += num
    print("Final sum is {:.2f}".format(total))
if __name__ == "__main__":
    main()