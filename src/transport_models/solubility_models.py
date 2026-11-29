import numpy as np
from scipy.optimize import root

# MODELLO DI HENRY
def henry(k_h, P_exp):
    return (k_h * P_exp)


# DUAL MODEL SORPTION
def DMS(k_h, C_prime, b, attivita):
    return ((k_h * attivita) + ((C_prime * b * attivita) / (1 + b * attivita)))


# MODELLO DI PARK
def Park_model(k_h, C_prime, b, K_agg, n, a):
    return ((k_h * a) + ((C_prime * b * a) / (1 + (b * a))) + (K_agg * (a ** n)))


def Flory_huggins_EoS_fit(chi_0, chi_1, K, vol_frac):
    # Questa EoS valuta il mdoello di Flory-Huggins per un chi dipendnente dala concentrazione. 
    # La funzione restituisce direttamente il logaritmo dlel'attività, non l'attività stessa. 
    chi = chi_1 + chi_0 / (1 + K * vol_frac)
    return np.log(vol_frac) + (1 - vol_frac) + (chi * ((1 - vol_frac) ** 2))


def Flory_huggins_chi_calculation(vol_frac, a):
    return (np.log(a/vol_frac) - (1 - vol_frac))/((1 - vol_frac)**2)


def chi_quadratic_formula(chi_0, chi_1, K, vol_frac):
    return chi_1 + chi_0 / (1 + K * vol_frac)


# MODELLO RUBBER
def Peng_Robinson_P(T, V_m, T_c, P_c, omega):
    R = 8.314  # J/(mol*K)
    k = 0.37464 + (1.54226 * omega) - 0.26992 * (omega ** 2)
    alfa = (1 + k * (1 - np.sqrt(T / T_c))) ** 2 
    a = (0.45724 * (R ** 2) * (T_c ** 2) * alfa) / P_c
    b = (0.07780 * R * T_c) / P_c
    P = (R * T) / (V_m - b) - (a / ((V_m ** 2) + (2 * V_m * b) - (b ** 2)))

    print("")
    print("-"*50)
    print("")
    print("The pressure computed from the Peng-Robinsone EoS is:", P)
    print("")

    return P


# MODELLO RUBBER
def Peng_Robinson_V(T, P, T_c, P_c, omega):
    R = 8.314  # J/(mol*K)
    k = 0.37464 + (1.54226 * omega) - 0.26992 * (omega ** 2)
    alfa = (1 + k * (1 - np.sqrt(T / T_c))) ** 2 
    a = (0.45724 * (R ** 2) * (T_c ** 2) * alfa) / P_c
    b = (0.07780 * R * T_c) / P_c
    A = (a * P) / ((R * T) ** 2)
    B = (b * P) / (R * T)
    def solve_cubic_peng_robinson(Z):
        return (Z ** 3) + ((B - 1) * (Z ** 2)) + ((A - (3 * (B ** 2)) - (2 * B)) * Z) + ((B ** 2) + (B ** 3) - (A * B))

    initial_guess = np.column_stack([np.ones_like(P), B - 1, A - 3*B**2 - 2*B, B**2 + B**3 - A*B])
    roots = np.array([np.roots(c) for c in initial_guess])
    roots_real = np.real(roots)
    mask_real = np.isclose(np.imag(roots), 0)
    roots_real[~mask_real] = -np.inf
    
    Z_solution = np.max(roots_real, axis=1)

    V_m = (Z_solution * R * T) / P

    print("")
    print("-"*50)
    print("")
    print("THIS IS THE SOLUTION OF THE VOLUME FOR THE PENG ROBINSON EoS:")
    print("")
    print("The Peng-Robinson EoS has generally 3 roots, this code only consider the maximum root (the one associated with the gas). If one want the liquid or biphasic molar volume, simply modify the np.max.")
    print("")
    print("The compressibility factor Z computed from the Peng-Robinson Eos is:", Z_solution)
    print("")
    print("The molar volume computed from the Peng-Robinsone EoS is:", V_m)
    return V_m


# MODELLO RUBBER
def Peng_Robinson_fugacity_coef(T, P, T_c, P_c, omega):
    R = 8.314  # J/(mol*K)
    k = 0.37464 + (1.54226 * omega) - 0.26992 * (omega ** 2)
    alfa = (1 + k * (1 - np.sqrt(T / T_c))) ** 2 
    a = (0.45724 * (R ** 2) * (T_c ** 2) * alfa) / P_c
    b = (0.07780 * R * T_c) / P_c
    A = (a * P) / ((R * T) ** 2)
    B = (b * P) / (R * T)

    V_m = Peng_Robinson_V(T, P, T_c, P_c, omega)
    Z = (P * V_m) / (R * T)
    print("")
    print("-"*50)
    print("")
    print("THIS IS THE SOLUTION OF THE FUGACITY COEFFICIENT FOR THE PENG ROBINSON EoS:")
    print("")
    print("The compressibility factor Z is:", Z)
    print("")

    fug_coef = np.exp((Z - 1) - np.log(Z - B) - ((A / (2 * np.sqrt(2) * B)) * np.log((Z + (1 + np.sqrt(2)) * B) / (Z + (1 - np.sqrt(2)) * B))))
    
    print("The fugacity coefficient computed from the Peng-Robinson EoS is:", fug_coef)
    print("")

    return fug_coef


# Funzione obiettivo: errore quadratico pesato
def weighted_residual_henry(params, P_exp, C_exp, err_C_exp):
    sum_res = 0
    k_h = params  # unpack dei parametri
    for i in range(len(P_exp)):
        C_fit = henry(k_h, P_exp[i])
        res = (((C_exp[i] - C_fit) ** 2) / (err_C_exp[i] ** 2))
        sum_res = sum_res + res
    return sum_res


# Funzione obiettivo: errore quadratico pesato
def weighted_residual_DMS(params, a, C_exp, err):
    sum_res = 0
    k_h, C_prime, b = params  # unpack dei parametri
    for i in range(len(a)):
        C_fit = DMS(k_h, C_prime, b, a[i])
        res = (((C_exp[i] - C_fit) ** 2) / (err[i] ** 2))
        sum_res = sum_res + res
    return sum_res


# Funzione obiettivo: errore quadratico pesato
def weighted_residual_Park(params, a, C_exp, err):
    sum_res = 0
    k_h, C_prime, b, K_agg, n = params  # unpack dei parametri
    for i in range(len(a)):
        C_fit = Park_model(k_h, C_prime, b, K_agg, n, a[i])
        res = (((C_exp[i] - C_fit) ** 2) / (err[i] ** 2))
        sum_res = sum_res + res
    return sum_res


# Funzione obiettivo: errore quadratico pesato
def weighted_residual_Flory_Huggins(params, vol_frac, a_exp):#, err):
    chi_0, chi_1, K = params  # unpack dei parametri

    chi_exp = Flory_huggins_chi_calculation(vol_frac, a_exp)

    chi_fit = chi_1 + chi_0 / (1 + K * vol_frac)

    return (chi_exp - chi_fit) / chi_exp



def NRMSE(y_exp, y_fit, N_points):
    NRMSE = 1 - ((((np.sum(y_exp - y_fit) / N_points) ** 2) / ((np.sum(y_exp) / N_points) ** 2)) ** (1/2)) 
    return NRMSE


def solubility_approx(C_eq, P_eq):
    C_eq = np.array(C_eq)
    P_eq = np.array(P_eq)
    return C_eq / P_eq


import numpy as np

def solubility_delta(C_eq, P_eq):
    C_eq = np.array(C_eq)
    P_eq = np.array(P_eq)
    
    if len(C_eq) != len(P_eq):
        raise ValueError("The arrays must be the same lenght.")
    
    C_eq = np.concatenate(([0], C_eq))
    P_eq = np.concatenate(([0], P_eq))

    delta_C = np.diff(C_eq)
    delta_P = np.diff(P_eq)

    S_vals = delta_C / delta_P

    P_mid = (P_eq[:-1] + P_eq[1:]) / 2.0
    
    return S_vals, P_mid