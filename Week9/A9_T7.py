########################################################
# Task A9_T7
# Developer Ene Vlad Andrei
# Date 2026-12-05
########################################################
import sys
import os
def main() -> None:
    print("Program starting.")
    if len(sys.argv) == 3:
        SrcFile = sys.argv[1]
        DstFile = sys.argv[2]
        print('Source file "{}"'.format(SrcFile))
        print('Destination file "{}"'.format(DstFile))
        copyFile(SrcFile, DstFile)
    else:
        showHelp()
    print("Program ending.")
    return None
def showHelp() -> None:
    print("Invalid amount of arguments.")
    print(f"[USAGE] python A9_T7.py src_file dst_file")
    return None
def copyFile(PSrcFile: str, PDstFile: str) -> None:
    print('Copying file "{}" to "{}".'.format(PSrcFile, PDstFile))
    Proceed = True
    if os.path.exists(PDstFile):
        print('Destination file "{}" already exists.'.format(PDstFile))
        answer = input("Do you want to overwrite it? (y/n): ")
        if str(answer).lower() != "y":
            Proceed = False
    if Proceed:
        try:
            with open(PSrcFile, 'rb') as src:
                with open(PDstFile, 'wb') as dest:
                    while True:
                        Buffer = src.read(1024)
                        if not Buffer:
                            break
                        dest.write(Buffer)
        except OSError:
            print('Couldn\'t copy "{}" to "{}".'.format(PSrcFile, PDstFile))
            print("Exiting program.")
            sys.exit(-1)
    return None
if __name__ == "__main__":
    main()