########################################################
# Task A10_T6
# Developer Ene Vlad Andrei
# Date 2026-12-07
########################################################
import copy
import time
from typing import Callable
def readValues(PFilename: str, PValues: list[int]) -> bool:
    PValues.clear()
    try:
        with open(PFilename, "r", encoding="UTF-8") as source:
            for line in source:
                data = line.strip()
                if data:
                    PValues.append(int(data))
    except (ValueError):
        print("Couldn't read file {}".format(PFilename))
        PValues.clear()
        return False
    return True
def quicksort(arr: list[int]) -> list[int]:
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [value for value in arr if value < pivot]
    middle = [value for value in arr if value == pivot]
    right = [value for value in arr if value > pivot]
    return quicksort(left) + middle + quicksort(right)
def bubbleSort(PNums: list[int], PAsc: bool = True) -> None:
    n = len(PNums)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if (PAsc and PNums[j] > PNums[j + 1]) or (
                not PAsc and PNums[j] < PNums[j + 1]
            ):
                PNums[j], PNums[j + 1] = PNums[j + 1], PNums[j]
def measureSortingTime(
    PSortingAlgorithm: Callable[[list[int]], object], PArr: list[int]
) -> int:
    StartTime = time.perf_counter_ns()
    PSortingAlgorithm(PArr)
    EndTime = time.perf_counter_ns()
    return EndTime - StartTime
def menu_options() -> None:
    print("Options:")
    print("1 - Read dataset values")
    print("2 - Measure speeds")
    print("3 - Save results")
    print("0 - Exit")
def main() -> None:
    print("Program starting.")
    Values: list[int] = []
    Results: list[str] = []
    DatasetFilename: str | None = None
    while True:
        menu_options()
        Choice = input("Your choice: ")
        if Choice == "1":
            Filename = input("Insert dataset filename: ")
            Results.clear()
            if readValues(Filename, Values):
                DatasetFilename = Filename
            else:
                DatasetFilename = None
            print()
        elif Choice == "2":
            BuiltinSortedTimeNs = measureSortingTime(
                sorted, copy.deepcopy(Values)
            )
            BubbleSortTimeNs = measureSortingTime(
                bubbleSort, copy.deepcopy(Values)
            )
            QuickSortTimeNs = measureSortingTime(
                quicksort, copy.deepcopy(Values)
            )
            Results = [
                "Measured speeds for dataset '{}':".format(DatasetFilename),
                " - Built-in sorted {} ns".format(BuiltinSortedTimeNs),
                " - Buble sort {} ns".format(BubbleSortTimeNs),
                " - Quick sort {} ns".format(QuickSortTimeNs),
            ]
            print("\n".join(Results))
            print()
        elif Choice == "3":
            Filename = input("Insert results filename: ")
            with open(Filename, "w", encoding="UTF-8") as resultsFile:
                resultsFile.write("\n".join(Results) + "\n")
            print()
        elif Choice == "0":
            print("Exiting program.")
            break
    Values.clear()
    Results.clear()
    print("\nProgram ending.")
    return None
if __name__ == "__main__":
    main()