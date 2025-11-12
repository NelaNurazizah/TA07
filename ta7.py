import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Parameter sistem
T0 = 90.0       # Suhu awal benda (°C)
Tamb = 30.0     # Suhu lingkungan (°C)
k = 0.1         # Konstanta pendinginan (1/menit)

# Model diferensial (Hukum Newton tentang pendinginan)
def dTdt(T, t):
    return -k * (T - Tamb)

# Waktu simulasi (0 sampai 60 menit)
t = np.linspace(0, 60, 100)

# Penyelesaian numerik ODE
T = odeint(dTdt, T0, t).flatten()

# Solusi analitik (untuk pembanding)
T_analitik = Tamb + (T0 - Tamb) * np.exp(-k * t)

# Plot hasil simulasi
plt.figure(figsize=(8,5))
plt.plot(t, T, 'b', label='Simulasi Numerik (odeint)')
plt.plot(t, T_analitik, 'r--', label='Persamaan Analitik')
plt.title('Simulasi Pendinginan Benda - Hukum Newton')
plt.xlabel('Waktu (menit)')
plt.ylabel('Suhu Benda (°C)')
plt.legend()
plt.grid(True)
plt.show()
