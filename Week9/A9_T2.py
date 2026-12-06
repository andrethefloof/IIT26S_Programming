########################################################
# Task A9_T2
# Developer Ene Vlad Andrei
# Date 2026-12-04
########################################################
import sys
def main():
    print("Program starting.")
    exitcodes()
def exitcodes():
    exitcode = int(input("Insert exit code(0-255): "))
    if exitcode == 0:
        print("Clean exit")
    else:
        print("Error code")
    sys.exit(exitcode)
if __name__ == "__main__":
    main()