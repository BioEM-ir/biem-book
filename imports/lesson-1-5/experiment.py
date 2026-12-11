import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import welch, periodogram

fs = 200
T = 20
rng = np.random.default_rng(42)
t = np.arange(int(fs*T))/fs
x = (15*np.cos(2*np.pi*10*t)
     + 5*np.cos(2*np.pi*20*t)
     + 3*np.cos(2*np.pi*50*t)
     + 4*rng.standard_normal(t.size))

f, P = periodogram(x, fs=fs, window='hann')
fw, Pw = welch(x, fs=fs, window='hann',
               nperseg=400, noverlap=200)

# Integrate the one-sided Welch density in the alpha band
band = (fw >= 8) & (fw < 13)
alpha = np.sum(Pw[band]) * (fw[1]-fw[0])
print(f'Estimated alpha-band power: {alpha:.2f} µV²')

plt.figure(figsize=(9, 3))
plt.plot(t[:400], x[:400])
plt.xlabel('Time (s)')
plt.ylabel('Voltage (µV)')
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 4))
plt.semilogy(f, P, alpha=.5, label='Periodogram')
plt.semilogy(fw, Pw, label='Welch PSD')
plt.axvspan(8, 13, alpha=.15, label='Alpha band')
plt.xlim(0, 65)
plt.xlabel('Frequency (Hz)')
plt.ylabel('PSD (µV²/Hz)')
plt.legend()
plt.tight_layout()
plt.show()
