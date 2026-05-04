import math
import matplotlib.pyplot as plt
import numpy as np

def bisection(f, a, b, tol=1e-6, max_iter=100):
    """Find the root using bisection method."""
    if f(a) * f(b) >= 0:
        raise ValueError("f(a) and f(b) must have different signs.")
    
    iteration = 0
    while iteration < max_iter:
        c = (a + b) / 2
        fc = f(c)

        if abs(fc) < tol or (b - a) / 2 < tol:
            return c, iteration + 1
    
        if f(a) * fc < 0:
            b = c
        else:
            a = c

            iteration += 1
            return (a + b) / 2, iteration
        
    # Problem 1: f(x) = 2x^3 - 4x^2 - 6
    def f1(x):
        return 2 * x**3 - 4 * x**2 - 6
    
    # Finding the roots
    print("Finding root for f1(x) = 2x^3 - 4x^2 - 6")
    print("="*50)
    test_intervals = [-3, -2, -1, 0, 1, 2, 3]
    roots = []

    for i in range(len(test_intervals) - 1):
        a, b = test_intervals[i], test_intervals[i + 1]
        if f1(a) * f1(b) < 0:
            root, iters = bisection(f1, a, b)
        roots.append(root)
        print(f"Root found in interval [{a}, {b}]:")
        print(f"  x = {root:.6f}")
        print(f"  f(x) = {f1(root):.10f}")
        print(f"  Iterations: {iters}")
        print()

    print(f"All roots found: {len(roots)}")


    
                  
