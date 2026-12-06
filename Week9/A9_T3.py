########################################################
# Task A9_T3
# Developer Ene Vlad Andrei
# Date 2026-12-04
########################################################
def main():
    print("Program starting.")
    readfileexistence()
def readfileexistence():
    filename = input("Insert filename: ")
    try:
        with open(filename, 'r') as file:
            print(f"## {filename} ##")
            print("\n".join(line.rstrip("\n") for line in file if line.strip()))
            print(f"## {filename} ##")
            print("Program ending.")
            return True
    except FileNotFoundError:
        print(f'Couldn\'t read file "{filename}".')
        return False
if __name__ == "__main__":
    main()