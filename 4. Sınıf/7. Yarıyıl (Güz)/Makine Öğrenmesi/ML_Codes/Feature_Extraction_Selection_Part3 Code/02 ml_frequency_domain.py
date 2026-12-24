import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftfreq
from scipy.signal import welch, find_peaks
from scipy.stats import skew, kurtosis, linregress
from scipy.stats import entropy

# Örnek sinyal oluşturma
fs = 1000  # Örnekleme frekansı (Hz)
t = np.linspace(0, 1, fs, endpoint=False)  # Zaman vektörü
signal = 0.5 * np.sin(2 * np.pi * 50 * t) 
signal += 0.3 * np.sin(2 * np.pi * 120 * t) 
signal += 0.1 * np.random.randn(len(t))

# Sinyalin gösterimi
plt.figure(figsize=(10, 4))
plt.plot(t, signal)
plt.title("Örnek Sinyal")
plt.xlabel("Zaman [s]")
plt.ylabel("Genlik")
plt.grid()
plt.show()

# 1. Hızlı Fourier Dönüşümü (FFT) ile Frekans Spektrumu Çıkarma
frequencies = fftfreq(len(signal), 1/fs)
fft_values = np.abs(fft(signal))

# Frekans spektrumunu görselleştirme
plt.figure(figsize=(10, 4))
plt.plot(frequencies[:len(frequencies)//2], fft_values[:len(fft_values)//2])
plt.title("Frekans Spektrumu (FFT)")
plt.xlabel("Frekans [Hz]")
plt.ylabel("Genlik")
plt.grid()
plt.show()

# 2. Spektral Güç Yoğunluğu (PSD) Hesaplama
frequencies_psd, psd = welch(signal, fs, nperseg=256)

plt.figure(figsize=(10, 4))
plt.semilogy(frequencies_psd, psd)
plt.title("Spektral Güç Yoğunluğu (PSD)")
plt.xlabel("Frekans [Hz]")
plt.ylabel("Güç Yoğunluğu")
plt.grid()
plt.show()

# 3. Tepe Frekanslarının Bulunması
peaks, _ = find_peaks(psd, height=0.01)
peak_freqs = frequencies_psd[peaks]
peak_values = psd[peaks]
print("Tepe Frekansları:", peak_freqs)

# Tepe frekanslarını görselleştirme
plt.figure(figsize=(10, 4))
plt.semilogy(frequencies_psd, psd)
plt.plot(peak_freqs, peak_values, "x", label="Tepe Frekansları")
plt.title("Tepe Frekanslarının Bulunması")
plt.xlabel("Frekans [Hz]")
plt.ylabel("Güç Yoğunluğu")
plt.legend()
plt.grid()
plt.show()

# 4. Bant Enerjisi Hesaplama (Belirli bir bant için)
def band_energy(frequencies, psd, f_min, f_max):
    band_mask = (frequencies >= f_min) & (frequencies <= f_max)
    band_power = np.sum(psd[band_mask])
    return band_power

energy_50_100 = band_energy(frequencies_psd, psd, 50, 100)
print(f"50-100 Hz Bant Enerjisi: {energy_50_100:.4f}")

# 5. Spektral Çarpıklık (Spectral Skewness)
spectral_skewness = skew(psd)
print(f"Spektral Çarpıklık: {spectral_skewness:.4f}")

# 6. Spektral Basıklık (Spectral Kurtosis)
spectral_kurtosis = kurtosis(psd)
print(f"Spektral Basıklık: {spectral_kurtosis:.4f}")

# 7. Spektral Entropi (Spectral Entropy)
psd_norm = psd / np.sum(psd)  # PSD'yi normalize et
spectral_entropy = entropy(psd_norm)
print(f"Spektral Entropi: {spectral_entropy:.4f}")

# 8. Spektral Eğiklik (Spectral Slope)
def spectral_slope(frequencies, psd):
    log_freq = np.log(frequencies[1:])  # İlk frekansı atla (log(0) tanımsızdır)
    log_psd = np.log(psd[1:])
    slope, _, _, _, _ = linregress(log_freq, log_psd)
    return slope

spectral_slope_value = spectral_slope(frequencies_psd, psd)
print(f"Spektral Eğiklik (Slope): {spectral_slope_value:.4f}")



