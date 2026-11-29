import numpy as np
from scipy.optimize import root
import matplotlib.pyplot as plt

R = 8.314


def EoS_Peng_Robinson(V, T, P, a, b):
    return ((R * T) / (V - b)) - (a / ((V ** 2) + 2 * b * V - (b ** 2))) - P


# Z CALCULATION WITH Peng Robinson
def Z_calc_Peng_Robinson(T_c, P_c, omega, T_current):
    
    # T_c in k, P_c in Pa
    a = (0.45724 * (R ** 2) * (T_c ** 2) / P_c) * ((1 + (0.37464 + (1.54226 * omega) - (0.26992 * (omega ** 2))) * (1 - ((T_current / T_c) ** 0.5))) ** 2)
    b = (0.0778 * R * T_c) / P_c

    P = np.linspace(1, 5000000, 1000)  # Pressure range, Pa
    V_guess = R * T_current / P  # Initial guess for molar volume, m^3/mol
    
    sol = root(EoS_Peng_Robinson, V_guess, args=(T_current, P, a, b)) # THE SOLUTION IS THE MOLAR VOLUME

    V_mol = sol.x if sol.success else None

    Z = (P * V_mol) / (R * T_current)

    # COEFFICIENTS FOR THE QUADRATIC FIT OF Z FACTOR
    coefficients = np.polyfit(P, Z, 2)
    C_2, C_1, C_0 = coefficients
    Z_fit = np.polyval(coefficients, P)

    # PLOT OF THE Z FACTOR: 
    plt.figure(figsize=(8,6))

    plt.errorbar(P, Z, fmt = 's', markersize = 0.8, color = 'darkblue')
    plt.plot(P, Z_fit, '-', color = 'darkgreen')
    plt.ylabel('Z Factor')
    plt.xlabel('Pressure [Pa]')
    plt.legend()
    plt.grid(True)
    plt.title('Z Correlation:')
    plt.tight_layout()
    plt.show()

    return C_0, C_1, C_2


# Formula for Z calculation from the EoS
def Z_correlation(C_0, C_1, C_2, P):
    return C_0 + (C_1 * P) + (C_2 * (P ** 2))