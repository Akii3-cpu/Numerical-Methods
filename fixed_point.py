import math

def fixed_point(g, x0, tol=1e-10):
    """
    Purely functional recursive fixed-point solver.
    
    Solves x = g(x) using fixed-point iteration.
    
    Parameters:
        g: Function representing the equation g(x)
        x0: Initial guess
        tol: Tolerance for convergence
    
    Returns:
        The fixed point x where x ≈ g(x)
    """
    def iterate(x_prev):
        x_next = g(x_prev)
        return x_next if abs(x_next - x_prev) < tol else iterate(x_next)
    
    return iterate(x0)


# Solve: x = sqrt(3 + ln(x))
if __name__ == "__main__":
    g = lambda x: math.sqrt(3 + math.log(x))
    result = fixed_point(g, x0=2.0)
    
    print("Solving: x = sqrt(3 + ln(x))")
    print(f"Solution: x = {result}")
    print(f"Verification: g(x) = {g(result)}")
    print(f"Error: |x - g(x)| = {abs(result - g(result))}")