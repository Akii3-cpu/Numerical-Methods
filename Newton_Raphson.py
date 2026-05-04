def newton(f, df, x0, tolerance=1e-6, max_iterations=100):
    """
    Purely functional recursive Newton-Raphson method implementation.
    
    Parameters:
    f: The function for which we are finding the root.
    df: The derivative of the function f.
    x0: The initial guess for the root.
    tolerance: The tolerance for convergence.
    max_iterations: The maximum number of iterations allowed.

    Returns: 
    Approximation of the root of the function f.
    """
    def newton_recursive(x, iteration):
        if iteration >= max_iterations:
            raise RuntimeError(f"Failed to converge after {max_iterations} iterations.")
        fx = f(x)

        if abs(fx) < tolerance:
            return x
        
        dfx = df(x)

        # Checks for derivative being zero to avoid division by zero
        if abs(dfx) < 1e-12:
            raise ValueError("Derivative is too close to zero; no convergence possible.")
        
        # Newton's Method: x_new = x - f(x) / f'(x)
        x_new = x - fx / dfx

        # Recursive call
        return newton_recursive(x_new, iteration + 1)
    
    return newton_recursive(x0, 0)


# Define the function and its derivative
def f(x):
    return x**5 - 4*x**3 + x - 7

def df(x):
    return 5*x**4 - 12*x**2 + 1


# Finding the roots
if __name__ == "__main__":
    initial_guess = [-2, 0, 2]
    print("Finding roots of f(x) = x^5 - 4x^3 + x - 7\n")

    for x0 in initial_guess:
        try:
            root = newton(f, df, x0)
            print(f"Initial guess: {x0:>3}")
            print(f"Root found: x ~ {root:.10f}")
            print(f"Verification: f({root:.10f}) = {f(root):.10f}\n")
        except (RuntimeError, ValueError) as e:
            print(f"Initial guess: x0 = {x0:>3}")
            print(f"Error: {e}\n")