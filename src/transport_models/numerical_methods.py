import json
import numpy as np
from pathlib import Path


# This bisection method is used if only the scalar value are used.
# 100 iterations should be sufficient
def bisection_scalar(f, interval, tol=1e-15, max_iter=100):
    a, b = interval
    fa = f(a)
    fb = f(b)

    # Controllo preliminare fondamentale
    if fa * fb > 0:
        # Invece di crashare, restituiamo un warning e il valore medio 
        # (spesso utile per non bloccare simulazioni lunghe)
        print("-"*50)
        print("")
        print(f"WARNING: No sign change in the interval [{a:.2e}, {b:.2e}].")
        print("")
        return 0.5 * (a + b)

    for i in range(max_iter):
        mid = 0.5 * (a + b)
        fmid = f(mid)

        # Criterio di arresto basato sulla precisione macchina
        if abs(fmid) < tol or (b - a) / 2 < tol:
            return mid

        if fa * fmid < 0:
            b = mid
            fb = fmid
        else:
            a = mid
            fa = fmid

    # Se arriviamo qui, la convergenza non è stata raggiunta
    print("-"*50)
    print("")
    print(f"WARNING: Bisection method has not found a solution in {max_iter} iterations.")
    print(f"The residual f(mid) is: {fmid:.2e}, the amplitute of the interva is: {(b-a):.2e}")
    print("")
    return 0.5 * (a + b)



# This function is written in the vectorized mode. If the computational cost
# of running the bisection_scalar function in the for cycle is too high, 
# using the vectorized version will eventually lower the time needed to get the solution.
# On the other hand, 100 repetition are suficient to get the convergence.  
# Tollerance lower than 1e-16 are lower than the precision of 64-bit numbers,
# so that can couse infinite loop. Also, 100 iterations are sufficient for normal funciton 
# to find the root. 
def bisection_vectorized(f, a, b, tol=1e-15, max_iter=100):
    fa = f(a)
    fb = f(b)
    
    bad_indices = np.where(fa * fb > 0)[0]
    if bad_indices.size > 0:
        print("-"*50)
        print("")
        print(f"WARNING: No sign change {bad_indices.size} nodes.")
        print(f"The problematic indices are: {bad_indices}")
        print("")
        # The code here is not interrupted, but the results in those nodes
        # are absolutely unreliable. Here there are no break, but one can add that. 

    converged = False
    
    for i in range(max_iter):
        mid = 0.5 * (a + b)
        fmid = f(mid)

        mask = (fa * fmid < 0)
        
        b = np.where(mask, mid, b)
        a = np.where(~mask, mid, a)
        fa = np.where(mask, fa, fmid)

        # If the tollerance is met, break the code.
        if np.max(b - a) < tol:
            converged = True
            break
    
    if not converged:
        # If the max iter is overcome, the code is returning the residual. 
        max_res = np.max(np.abs(b - a))
        print("-"*50)
        print("")
        print(f"WARNING: Bisection method has not reached convergence in {max_iter} iterations.")
        print(f"The maximum residual in the array is: {max_res:.2e}")
        print("")
        # raise RuntimeError("Bisection method has not reached convergence"") 

    return 0.5 * (a + b), converged


def bisection_vectorized_safe(f, a, b, tol=1e-12, max_iter=100):

    a = np.array(a, dtype=float, copy=True)
    b = np.array(b, dtype=float, copy=True)

    fa = f(a)
    fb = f(b)

    ok = np.isfinite(fa) & np.isfinite(fb) & (fa * fb <= 0)
    
    if not np.all(ok):
        return 0.5 * (a + b), ok
    for _ in range(max_iter):
        mid = 0.5 * (a + b)
        fm = f(mid)
        left = fa * fm <= 0
        b = np.where(left, mid, b)
        a = np.where(left, a, mid)
        fa = np.where(left, fa, fm)
        if np.max(b - a) < tol:
            break
    return 0.5 * (a + b), ok



PROJECT_ROOT = Path(__file__).resolve().parents[1]

def load_kh(gas, membrane):

    param_file = PROJECT_ROOT / "FIT_RESULTS" / f"solubility_{gas}.json"

    if not param_file.exists():
        raise FileNotFoundError(f"File not found: {param_file}")

    with open(param_file, "r") as f:
        params = json.load(f)

    if membrane not in params:
        raise KeyError(
            f"Membrane '{membrane}' not found in {param_file}. "
            f"Available: {list(params.keys())}"
        )

    return params[membrane]["k_h"]


def load_DMS(gas, membrane):

    param_file = PROJECT_ROOT / "FIT_RESULTS" / f"solubility_{gas}.json"

    if not param_file.exists():
        raise FileNotFoundError(f"File not found: {param_file}")

    with open(param_file, "r") as f:
        params = json.load(f)

    if membrane not in params:
        raise KeyError(
            f"Membrane '{membrane}' not found in {param_file}. "
            f"Available: {list(params.keys())}"
        )
    
    results = np.array([params[membrane]["k_h"], params[membrane]["C_prime"], params[membrane]["b"]])

    return results


def load_Park(gas, membrane):

    param_file = PROJECT_ROOT / "FIT_RESULTS" / f"solubility_{gas}.json"

    if not param_file.exists():
        raise FileNotFoundError(f"File not found: {param_file}")

    with open(param_file, "r") as f:
        params = json.load(f)

    if membrane not in params:
        raise KeyError(
            f"Membrane '{membrane}' not found in {param_file}. "
            f"Available: {list(params.keys())}"
        )
    
    results = np.array([params[membrane]["k_h"], params[membrane]["C_prime"], params[membrane]["b"], params[membrane]["K_agg"], params[membrane]["n"]])

    return results

