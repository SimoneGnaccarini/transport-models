import numpy as np

def perry_P_sat_H2O(T):
    
    C_1 = 73.649
    C_2 = -7258.2
    C_3 = -7.3037
    C_4 = 4.1653e-6
    C_5 = 2

    # Calculate Sat. Pressure
    P_sat = np.exp(C_1 + (C_2 / T) + (C_3 * np.log(T))+ (C_4 * (T ** C_5)))
    
    return P_sat