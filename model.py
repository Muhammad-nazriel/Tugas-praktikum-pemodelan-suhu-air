# water_heater_model.py
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# ===============================================================
# PARAMETER SISTEM
# ===============================================================
# Sistem: Pemodelan suhu air dalam tangki pemanas (water heater)
# Persamaan dasar:
#   C * dT/dt = Q_in - k * (T - T_env)
# ---------------------------------------------------------------
C = 4.2e5       # J/°C, kapasitas panas air dalam tangki
k = 30          # W/°C, koefisien kehilangan panas ke lingkungan
T_env = 25      # °C, suhu lingkungan
T0 = 25         # °C, suhu awal air
t_end = 7200    # s, durasi simulasi (2 jam)
dt = 1.0        # s, langkah waktu simulasi

# ===============================================================
# MODEL ODE: dT/dt = (Q_in - k*(T - T_env)) / C
# ===============================================================
def dTdt(T, t, Q_func):
    Q_in = Q_func(t)
    return (Q_in - k*(T - T_env)) / C

# ===============================================================
# BERBAGAI BENTUK MASUKAN DAYA PEMANAS Q_in(t)
# ===============================================================
def step_heater(Q_value=2000, t_start=0, t_end=7200):
    """Step input: pemanas menyala konstan"""
    return lambda t: Q_value if (t_start <= t <= t_end) else 0.0

def ramp_heater(t0=0, slope=0.5):
    """Ramp input: daya pemanas meningkat perlahan"""
    return lambda t: max(0.0, (t - t0) * slope)

def sinus_heater(Q_mean=1500, amp=500, period=3600):
    """Sinusoidal input: variasi siang-malam"""
    return lambda t: Q_mean + amp * np.sin(2 * np.pi * t / period)

def impulse_heater(t0=1200, width=60, amp=4000):
    """Impulse input: ledakan panas singkat"""
    return lambda t: amp if (t0 <= t <= t0 + width) else 0.0

# ===============================================================
# FUNGSI SIMULASI MENGGUNAKAN ODEINT
# ===============================================================
def simulate(Q_func, t_end=t_end, dt=dt):
    t = np.arange(0, t_end+dt, dt)
    sol = odeint(dTdt, T0, t, args=(Q_func,))
    T = sol.flatten()
    return t, T

# ===============================================================
# SCENARIO 1️⃣ : STEP INPUT (Pemanas ON konstan)
# ===============================================================
Q_func = step_heater(Q_value=2000, t_start=0, t_end=7200)
t, T = simulate(Q_func)

plt.figure(figsize=(8,4))
plt.plot(t/60, T, color="tab:red", label="Suhu Air (°C)")
plt.axhline(60, color='gray', linestyle='--', label="Target 60°C")
plt.title("Step Input - Pemanas ON Konstan")
plt.xlabel("Waktu (menit)")
plt.ylabel("Suhu (°C)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# ===============================================================
# SCENARIO 2️⃣ : RAMP INPUT (Daya pemanas naik perlahan)
# ===============================================================
Q_func = ramp_heater(t0=0, slope=0.6)
t2, T2 = simulate(Q_func)

plt.figure(figsize=(8,4))
plt.plot(t2/60, T2, color="tab:orange", label="Suhu Air (°C)")
plt.title("Ramp Input - Daya Pemanas Naik Perlahan")
plt.xlabel("Waktu (menit)")
plt.ylabel("Suhu (°C)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# ===============================================================
# SCENARIO 3️⃣ : SINUSOIDAL INPUT (Pola Siang–Malam)
# ===============================================================
Q_func = sinus_heater(Q_mean=1500, amp=500, period=3600)
t3, T3 = simulate(Q_func)

plt.figure(figsize=(8,4))
plt.plot(t3/60, T3, color="tab:purple", label="Suhu Air (°C)")
plt.title("Sinusoidal Input - Variasi Siang dan Malam")
plt.xlabel("Waktu (menit)")
plt.ylabel("Suhu (°C)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# ===============================================================
# SCENARIO 4️⃣ : IMPULSE INPUT (Ledakan panas sesaat)
# ===============================================================
Q_func = impulse_heater(t0=1200, width=120, amp=4000)
t4, T4 = simulate(Q_func)

plt.figure(figsize=(8,4))
plt.plot(t4/60, T4, color="tab:green", label="Suhu Air (°C)")
plt.title("Impulse Input - Ledakan Panas Singkat")
plt.xlabel("Waktu (menit)")
plt.ylabel("Suhu (°C)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
