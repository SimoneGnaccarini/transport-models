import numpy as np
from scipy.optimize import root_scalar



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

    #print("")
    #print("-"*50)
    #print("")
    #print("THIS IS THE SOLUTION OF THE VOLUME FOR THE PENG ROBINSON EoS:")
    #print("")
    #print("The Peng-Robinson EoS has generally 3 roots, this code only consider the maximum root (the one associated with the gas). If one want the liquid or biphasic molar volume, simply modify the np.max.")
    #print("")
    #print("The compressibility factor Z computed from the Peng-Robinson Eos is:", Z_solution)
    #print("")
    #print("The molar volume computed from the Peng-Robinsone EoS is:", V_m)
    return V_m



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
    #print("")
    #print("-"*50)
    #print("")
    #print("THIS IS THE SOLUTION OF THE FUGACITY COEFFICIENT FOR THE PENG ROBINSON EoS:")
    #print("")
    #print("The compressibility factor Z is:", Z)
    #print("")

    fug_coef = np.exp((Z - 1) - np.log(Z - B) - ((A / (2 * np.sqrt(2) * B)) * np.log((Z + (1 + np.sqrt(2)) * B) / (Z + (1 - np.sqrt(2)) * B))))
    
    #print("The fugacity coefficient computed from the Peng-Robinson EoS is:", fug_coef)
    #print("")

    return fug_coef



# Pressure in bars!
def flory_huggins_from_P_to_a(T, P, temp_crit, P_crit, omega, C, V_CO2_eff):

    #print("")
    #print("The activity is calculated throught the Peng-Robinson Eos: the activity is calculated by: a = fugacity_gas / fugacity_gas_reference_state.")
    #print("The CO2 at 35 °C is above the critical temperature (31 °C): the reference state is then the fugacity at the saturated pressure at the temperature of the test,")
    #print("which is the maximum pressure the gas can reach.")
    #print("For a gas below the critical temperature (water at 35 degree for instance), the reference state is always the saturated pressure at the temperature.")
    #print("")
    #print("The fugacity of the gas is calculated by: fugacity_gas = fugacity_coefficient (form the peng-Robinson EoS) (T_test, P_test) * P_test")
    #print("")
    #print("The fugacity of the reference state is calculated by: fugacity_gas = fugacity_coefficient_ref_state (form the peng-Robinson EoS) (T_test, P_saturated_interpolated) * P_saturated_interpolated")
    #print("")
    #print("The CO2 activity needs to be in the range 0-1, in order to get meaningfull FH parameters. One indeed can also consider the reference state as the fugacity of the ideal gas at 1 bar,")
    #print("thus the fugacity coeficient is 1 (ideal gas state) and the pressure is 1 bar, scaling all the results to just 1.")

    fug_coef_gas = Peng_Robinson_fugacity_coef(T, P * 1e5, temp_crit, P_crit, omega)
    fug_coef_ref = Peng_Robinson_fugacity_coef(T, P_crit, temp_crit, P_crit, omega)
    a = (fug_coef_gas * P * 1e5) / (fug_coef_ref * P_crit)

    mol = (C * 101325 * 1e-6) / (8.314 * 273.15) # in questo modo ottengo le mol/cm3_pol
    vol_CO2 = mol * V_CO2_eff # volume fraction of the gas in the polymer. 
    vol_frac = vol_CO2 / (vol_CO2 + 1) # volume fraction of the gas in the polymer.

    #print("")
    #print("-"*50)
    #print("")
    #print("The volume fraction is calcualted here with the approximation of the incompressibility of the liquid CO2 solubilized in th epolymer.")
    #print("Indeed the volume fraction is calculated as: phi = V_CO2_solubilized_polymer / (V_CO2_solubilized_polymer + V_polymer)")
    #print("However, the caluclation of the CO2 siolubilized in the polymer is done with the help of a EoS like the PC-SAFT or Sanchez Lacombe, ")
    #print("becausa is important to get the partial molar volum of CO2 in the polymer: \nabla V_tot / \nabla n_CO2 ")
    #print("Stated that the V_too_mix [m3] = \sum (n_i * V_mol_part_i), the VOl_CO2_solubilized_polymer = n_CO2 * V_mol_part_CO2.")
    #print("")
    #print("-"*50)
    #print("")
    #print("Before doing the fitting and the chi parameter caluclation, let's check if the data are in a good range for the solver:")
    
    chi_i = (np.log(a/vol_frac) - (1 - vol_frac))/((1 - vol_frac)**2)

    #print("By caclualting the chi_i parameter for every points from the activity and volume fraction, one can print the results and check if they are dispersed or in line.")
    #print("Indeed, if they are dispersed, the activity and volume fraction data are not in a good range. If they are in line, the chi parameter depend on the concentration.")
    #print("if they are constant, the chi parameter is independent on concentration of the solute in the polymer.")
    #print("")
    #print("Chi_i values:", chi_i)

    return a, vol_frac, chi_i



def flory_huggins_from_a_to_P(T, P_crit, temp_crit, omega, vol_frac_fit, V_CO2_eff, a_fit):
    
    Vol_CO2 = vol_frac_fit / (1 - vol_frac_fit)
    mol = Vol_CO2 / V_CO2_eff
    C_fit = (mol * 8.314 * 273.15) / (101325 * 1e-6)

    def pressure_from_activity(a_target, T, P_ref, fug_ref, T_c, P_c, omega):
        def objective(P):
            phi = Peng_Robinson_fugacity_coef(T, P, T_c, P_c, omega)
            f = phi * P 
            a_model = f / (fug_ref * P_ref)
            return a_model - a_target

        sol = root_scalar(objective, x0=5e5, method='newton')
        return sol.root
    
    P_fit = []
    fug_coef_ref = Peng_Robinson_fugacity_coef(T, P_crit, temp_crit, P_crit, omega)
    for i in range(len(a_fit)):
        P_val = pressure_from_activity(a_fit[i], T, P_crit, fug_coef_ref, temp_crit, P_crit, omega)
        P_fit.append(P_val)
    P_fit = np.array(P_fit) 
    
    return C_fit, P_fit



def solve_implicit_vol_frac_from_FH(ln_a_target, chi_0, chi_1, K_param):
    def obj(vol_frac):
        chi = chi_1 + chi_0 / (1 + K_param * vol_frac)
        return np.log(vol_frac) + (1 - vol_frac) + chi * (1 - vol_frac)**2 - ln_a_target

    return np.root(obj, x0=np.full_like(ln_a_target, 0.01)).x



def flory_huggins_from_P_to_C(T, P_fit, temp_crit, P_crit, omega, V_CO2_eff, chi_0, chi_1, K_param):

    fug_coef_gas = Peng_Robinson_fugacity_coef(T, P_fit * 1e5, temp_crit, P_crit, omega)
    fug_coef_ref = Peng_Robinson_fugacity_coef(T, P_crit, temp_crit, P_crit, omega)
    a = (fug_coef_gas * P_fit * 1e5) / (fug_coef_ref * P_crit)

    vol_frac_fit = solve_implicit_vol_frac_from_FH(np.log(a), chi_0, chi_1, K_param)

    vol_CO2 = vol_frac_fit / (1 - vol_frac_fit)
    mol = vol_CO2 / V_CO2_eff
    C_fit = (mol * 8.314 * 273.15) / (101325 * 1e-6)
    
    return C_fit