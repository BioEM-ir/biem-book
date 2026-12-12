import numpy as np
import matplotlib.pyplot as plt

c = 299792458.0

# Ring parameters
R = 50e-6
L = 2*np.pi*R

lambda0 = 1550e-9
ng = 2.0

# Power attenuation in dB/cm
loss_dB_cm = 1.0

# Convert to natural power attenuation per metre
alphaP = loss_dB_cm*100*np.log(10)/10

a = np.exp(-alphaP*L/2)

# Critical coupling in the ideal model
t = a

f0 = c/lambda0

FSR = c/(ng*L)

# Modal index perturbation
delta_neff = 2e-4

delta_beta = (
    2*np.pi/lambda0
    * delta_neff
)

f = f0 + np.linspace(
    -1.5*FSR,
    1.5*FSR,
    30001
)

def ring_transmission(phase):

    numerator = (
        t*t + a*a
        - 2*t*a*np.cos(phase)
    )

    denominator = (
        1 + t*t*a*a
        - 2*t*a*np.cos(phase)
    )

    return numerator/denominator

# Linearized phase around a reference resonance
phi0 = (
    2*np.pi*(f-f0)
    * ng*L/c
)

T0 = ring_transmission(phi0)

T1 = ring_transmission(
    phi0 + delta_beta*L
)

Qi = 2*np.pi*ng/(lambda0*alphaP)

print("FSR (GHz):", FSR/1e9)
print("Intrinsic Q:", Qi)

print(
    "Approximate wavelength shift (pm):",
    lambda0/ng*delta_neff*1e12
)

plt.plot(
    (f-f0)/1e9, T0,
    label="Reference"
)

plt.plot(
    (f-f0)/1e9, T1,
    label="Perturbed"
)

plt.xlabel("Frequency detuning (GHz)")
plt.ylabel("Through-port transmission")
plt.legend()
plt.grid(alpha=0.25)
plt.show()