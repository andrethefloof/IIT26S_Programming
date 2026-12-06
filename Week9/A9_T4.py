########################################################
# Task A9_T4
# Developer Ene Vlad Andrei
# Date 2026-12-04
########################################################
def main():
    print("Program starting.")
    collectCelsius()
def collectCelsius():
    celsius = []
    TEMP_MIN = -273.15
    TEMP_MAX = 10000
    value = input("Insert Celsius: ")
    try:
        temp = float(value)
        if TEMP_MIN <= temp <= TEMP_MAX:
            celsius.append(temp)
            print(f"You inserted {temp:.1f} °C")
            print("Program ending.")
        else:
            print(f"{temp} temperature out of range.")
            print("Program ending.")
    except ValueError:
        print(f"Could not convert string to float: '{value}'")
        print("Program ending.")
    return celsius
if __name__ == "__main__":
    main()