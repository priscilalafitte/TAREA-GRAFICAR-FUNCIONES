


import numpy as np #mates
import matplotlib.pyplot as plt #graficos
import sympy as sp #simbolico
from scipy.integrate import simpson #integracion numerica
from scipy.integrate import cumulative_trapezoid
import ipywidgets as widgets




def ejercicio1():
    
    t = sp.Symbol('t')

    
    fx = 6 * sp.exp(-t/3) * sp.cos(2*sp.pi*t + sp.pi/4)

    # derivadas
    dx = sp.diff(fx, t)
    ddx = sp.diff(dx, t)

    # tiempo numérico
    tn = np.linspace(0, 6, 100)

    # convertir a funciones numéricas
    fx_num = sp.lambdify(t, fx, 'numpy')
    dx_num = sp.lambdify(t, dx, 'numpy')
    ddx_num = sp.lambdify(t, ddx, 'numpy')

    # evaluar en muchos tiempos
    fx_vals = fx_num(tn)
    dx_vals = dx_num(tn)
    ddx_vals = ddx_num(tn)

    # gráfica
    fig, axs = plt.subplots(figsize=(12, 8))

    axs.plot(tn, fx_vals, 'r', label='x(t)')
    axs.plot(tn, dx_vals, 'b', label='v(t)')
    axs.plot(tn, ddx_vals, 'g', label='a(t)')

    axs.set_title("Gráficas")
    axs.set_xlabel("Tiempo (t)")
    axs.set_ylabel("Magnitud")
    axs.grid(True)
    axs.legend()

    plt.show()
  
    integral_v_total = simpson(dx_vals, tn)
    integral_a_total = simpson(ddx_vals, tn)

    
    # Integral 
    
    integral_v_acum = cumulative_trapezoid(dx_vals, tn, initial=0)
    integral_a_acum = cumulative_trapezoid(ddx_vals, tn, initial=0)

    
    print(f"Integral velocidad según simpson(0 a 6): {integral_v_total}")
    print(f"Integral aceleración según simpson(0 a 6): {integral_a_total}")


    print(f"según trapezoid: {integral_v_acum[-1]}")
    print(f" según trapezoid: {integral_a_acum[-1]}")

ejercicio1()






