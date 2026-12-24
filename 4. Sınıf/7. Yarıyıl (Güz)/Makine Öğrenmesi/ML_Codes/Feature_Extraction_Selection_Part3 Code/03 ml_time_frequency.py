# Aşağıdaki kütüphanlerin sisteminizde kuruu olması lazım.
# Özellikle pywt emd kütüphaneleri olmalı diğerleri zaten mevcuttur.
# pip install numpy scipy matplotlib pywt emd
# pip install EMD-signal

import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftfreq
from scipy.signal import stft, hilbert
import pywt
from PyEMD import EMD

# Örnek sinyal oluşturma (2 farklı frekansta sinyal ve rastgele gürültü)
fs = 1000  # Örnekleme frekansı (Hz)
t = np.linspace(0, 1, fs, endpoint=False)  # Zaman vektörü (1 saniye)
signal = 0.6 * np.sin(2 * np.pi * 50 * t) + 0.4 * np.sin(2 * np.pi * 120 * t) + 0.1 * np.random.randn(len(t))

# Sinyalin gösterimi
plt.figure(figsize=(10, 4))
plt.plot(t, signal)
plt.title("Örnek Sinyal")
plt.xlabel("Zaman [s]")
plt.ylabel("Genlik")
plt.grid()
plt.show()

### 1. Dalgacık Dönüşümü (Wavelet Transform) ###
def wavelet_transform(signal):
    wavelet = 'cmor'
    scales = np.arange(1, 128)
    coefficients, frequencies = pywt.cwt(signal, scales, wavelet, 1/fs)
    return coefficients, frequencies

coefficients, frequencies = wavelet_transform(signal)

plt.figure(figsize=(10, 6))
plt.imshow(np.abs(coefficients), extent=[0, 1, 1, 128], cmap='jet', aspect='auto')
plt.title("Dalgacık Dönüşümü (CWT)")
plt.ylabel("Ölçekler")
plt.xlabel("Zaman [s]")
plt.colorbar(label='Katsayı Büyüklüğü')
plt.show()

### 2. Kısa Zamanlı Fourier Dönüşümü (Short-Time Fourier Transform, STFT) ###
def short_time_fourier_transform(signal):
    f, t, Zxx = stft(signal, fs=fs, nperseg=256)
    return f, t, Zxx

frequencies_stft, times_stft, Zxx = short_time_fourier_transform(signal)

plt.figure(figsize=(10, 6))
plt.pcolormesh(times_stft, frequencies_stft, np.abs(Zxx), shading='gouraud')
plt.title("Kısa Zamanlı Fourier Dönüşümü (STFT)")
plt.ylabel("Frekans [Hz]")
plt.xlabel("Zaman [s]")
plt.colorbar(label='Genlik')
plt.show()

### 3. Hilbert Dönüşümü ###
def hilbert_transform(signal):
    analytic_signal = hilbert(signal)
    amplitude_envelope = np.abs(analytic_signal)
    instantaneous_phase = np.angle(analytic_signal)
    instantaneous_frequency = np.diff(np.unwrap(instantaneous_phase)) * fs / (2.0 * np.pi)
    return amplitude_envelope, instantaneous_phase, instantaneous_frequency

amplitude_envelope, instantaneous_phase, instantaneous_frequency = hilbert_transform(signal)

plt.figure(figsize=(10, 4))
plt.plot(t, amplitude_envelope)
plt.title("Hilbert Dönüşümü - Anlık Genlik")
plt.xlabel("Zaman [s]")
plt.ylabel("Genlik")
plt.grid()
plt.show()

### 4. Empirik Mod Dekompozisyonu (Empirical Mode Decomposition, EMD) ###
def empirical_mode_decomposition(signal):
    emd = EMD()
    imfs = emd(signal)
    return imfs

imfs = empirical_mode_decomposition(signal)

plt.figure(figsize=(10, 8))
for i, imf in enumerate(imfs):
    plt.subplot(len(imfs), 1, i + 1)
    plt.plot(t, imf)
    plt.title(f"IMF {i+1}")
    plt.grid()
plt.tight_layout()
plt.show()
