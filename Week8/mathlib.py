def add(PAddend1: float, PAddend2: float) -> float:
    return float(PAddend1) + float(PAddend2)
def subtract(PMinuend: float, PSubtrahend: float) -> float:
    return float(PMinuend) - float(PSubtrahend)
def multiply(PMultiplicant: float, PMultiplier: float) -> float:
    return float(PMultiplicant) * float(PMultiplier)
def divide(PDividend: float, PDivisor: float) -> float:
    PDividend = float(PDividend)
    PDivisor = float(PDivisor)
    if PDivisor == 0.0:
        print("Divisor can't be zero.")
        return 0.0
    return PDividend / PDivisor