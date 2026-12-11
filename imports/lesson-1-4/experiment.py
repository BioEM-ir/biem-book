import numpy as np
import matplotlib.pyplot as plt

rho1, c1 = 1000., 1540.
rho2, c2 = 1850., 3000.
f = 1e6
Z1, Z2 = rho1*c1, rho2*c2
r = (Z2-Z1)/(Z2+Z1)
t = 2*Z2/(Z1+Z2)
k1, k2 = 2*np.pi*f/c1, 2*np.pi*f/c2
z1 = np.linspace(-0.006, 0, 1000)
z2 = np.linspace(0, 0.006, 1000)
# Unit peak incident pressure; e^(i omega t) convention
p1 = np.exp(-1j*k1*z1) + r*np.exp(1j*k1*z1)
p2 = t*np.exp(-1j*k2*z2)
R, T = r*r, Z1/Z2*t*t
print(f'R={R:.4f}, T={T:.4f}, R+T={R+T:.4f}')
plt.plot(z1*1000, p1.real, label='Incident + reflected')
plt.plot(z2*1000, p2.real, label='Transmitted')
plt.axvline(0, ls='--', color='gray')
plt.xlabel('Position (mm)')
plt.ylabel('Normalized pressure at t=0')
plt.legend(); plt.grid(alpha=.25); plt.show()
