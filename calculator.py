#!/usr/bin/env python3
"""Simple calculator app."""

def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 4:
        print("Usage: calculator.py <num1> <operation> <num2>")
        print("Operations: add, sub, mul, div")
        sys.exit(1)
    
    num1 = float(sys.argv[1])
    op = sys.argv[2]
    num2 = float(sys.argv[3])
    
    ops = {"add": add, "sub": subtract, "mul": multiply, "div": divide}
    if op not in ops:
        print(f"Unknown operation: {op}")
        sys.exit(1)
    
    result = ops[op](num1, num2)
    print(f"Result: {result}")
