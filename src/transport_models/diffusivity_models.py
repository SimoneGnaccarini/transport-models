import numpy as np


def exp_corr_D(D_0, beta, C_average_exp):
    return (D_0 * np.exp(beta * C_average_exp))


def exp_corr_D_quad(D_0, beta, gamma, C_average_exp):
    return (D_0 * np.exp((beta * C_average_exp) + (gamma * (C_average_exp ** 2))))


def weighted_residual_exp_D(params, C_average_exp, D_exp, err_D_exp):
    sum_res = 0
    D_0, beta = params  # unpack dei parametri
    for i in range(len(C_average_exp)):
        D_fit = exp_corr_D(D_0, beta, C_average_exp[i])
        res = (((D_exp[i] - D_fit) ** 2)/ (err_D_exp[i] ** 2))
        sum_res = sum_res + res
    return sum_res


def weighted_residual_exp_D_quad(params, C_average_exp, D_exp, err_D_exp):
    sum_res = 0
    D_0, beta, gamma = params  # unpack dei parametri
    for i in range(len(C_average_exp)):
        D_fit = exp_corr_D_quad(D_0, beta, gamma, C_average_exp[i])
        res = (((D_exp[i] - D_fit) ** 2)/ (err_D_exp[i] ** 2))
        sum_res = sum_res + res
    return sum_res


def NRMSE(y_exp, y_fit, N_points):
    NRMSE = 1 - ((((np.sum(y_exp - y_fit) / N_points) ** 2) / ((np.sum(y_exp) / N_points) ** 2)) ** (1/2)) 
    return NRMSE


# This function provides the M(t)/M_inf function of the Diffusivity coefficient. The correlation could be found 
# in the Crank book. This is the correlation for the "diffusion in the plane sheet", where the concentration in 
# the gas phase is constant. Therefore, no q_n is solved. The correlation can be found at page 48 of the book.
def crank_fick_fit(M_0, M_inf, D, t, l):
    # l is the semi-thickness
    #print("")
    #print("-"*50)
    #print("")
    n = 0
    S = 0
    S_sum = 0
    N_max = 100000
    for n in range(N_max):
        S = (8 / ((((2 * n) + 1) ** 2) * (np.pi ** 2))) * np.exp((- D * (((2 * n) + 1) ** 2) * (np.pi ** 2) * t) / (4 * (l ** 2)))
        S_sum = S_sum + S
        #print(S)
        if np.all(np.abs(S) < 1e-12):    
            break
    # The function returns the M_t value.
    return M_0 + ((M_inf- M_0) * (1 - S_sum))


def weighted_residual_crank_fick_no_omega(params, M_t_exp, t_exp, M_inf, l):
    sum_res = 0
    M_0, log_D, = params  # unpack dei parametri
    D = np.exp(log_D)
    M_t_fit = crank_fick_fit(M_0, M_inf, D, t_exp, l)
    residuals = (M_t_fit - M_t_exp)
    return residuals


def weighted_residual_crank_fick_with_omega(params, M_t_exp, t_exp, M_inf, l, D_peso):
    sum_res = 0
    M_0, log_D, = params  # unpack dei parametri
    D = np.exp(log_D)
    M_t_fit = crank_fick_fit(M_0, M_inf, D, t_exp, l)
    tau_D = (l ** 2) / D_peso
    tau_1 = (4.0 * l**2) / (D_peso * np.pi**2)
    p = 2
    omega_1 = 1.0 / (1.0 + (t_exp / tau_1)**p)
    residuals = np.sqrt(omega_1) * (M_t_fit - M_t_exp)
    return residuals


def ratio_M_t_M_inf(M_t, M_0, M_inf):
    return (M_t - M_0) / (M_inf - M_0)