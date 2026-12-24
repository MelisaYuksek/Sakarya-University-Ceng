# Bu özelliklerin çıkarılması için kullanılan aşağıdaki kütüphaneler kurulmalıdır.
# numpy, scipy, matplotlib ve statsmodels kütüphaneleri
# özellikle statsmodels kütüphanesini kurmanız gerekiyor.
# pip install statsmodels

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import correlate
from statsmodels.tsa.stattools import acf, pacf
from scipy import stats

# Örnek zaman serisi oluşturma
np.random.seed(42)
n = 200
t = np.linspace(0, 10, n)
signal1 = 0.5 * np.sin(2 * np.pi * 0.5 * t) + 0.1 * np.random.randn(n)
signal2 = 0.5 * np.cos(2 * np.pi * 0.5 * t) + 0.1 * np.random.randn(n)

plt.figure(figsize=(10, 4))
plt.plot(t, signal1, label='Sinyal 1')
plt.plot(t, signal2, label='Sinyal 2')
plt.title("Örnek Zaman Serisi")
plt.xlabel("Zaman")
plt.ylabel("Genlik")
plt.legend()
plt.grid()
plt.show()

### 1. Autokorelasyon (Autocorrelation) ###
def plot_autocorrelation(signal, lags=20):
    autocorr_values = acf(signal, nlags=lags, fft=True)
    plt.figure(figsize=(10, 4))
    plt.stem(range(lags+1), autocorr_values)
    plt.title("Autokorelasyon")
    plt.xlabel("Gecikme (Lag)")
    plt.ylabel("Korelasyon")
    plt.grid()
    plt.show()
    return autocorr_values

autocorr_values = plot_autocorrelation(signal1)
print("Autokorelasyon Değerleri:", autocorr_values)

### 2. Kendi Kendine Özgü Korelasyon (Partial Autocorrelation) ###
def plot_partial_autocorrelation(signal, lags=20):
    pacorr_values = pacf(signal, nlags=lags)
    plt.figure(figsize=(10, 4))
    plt.stem(range(lags+1), pacorr_values)
    plt.title("Partial Autokorelasyon")
    plt.xlabel("Gecikme (Lag)")
    plt.ylabel("Korelasyon")
    plt.grid()
    plt.show()
    return pacorr_values

pacorr_values = plot_partial_autocorrelation(signal1)
print("Partial Autokorelasyon Değerleri:", pacorr_values)

### 3. Çapraz Korelasyon (Cross-Correlation) ###
def plot_cross_correlation(signal1, signal2):
    cross_corr = correlate(signal1, signal2, mode='full')
    lags = np.arange(-len(signal1) + 1, len(signal1))
    plt.figure(figsize=(10, 4))
    plt.plot(lags, cross_corr)
    plt.title("Çapraz Korelasyon")
    plt.xlabel("Gecikme (Lag)")
    plt.ylabel("Korelasyon")
    plt.grid()
    plt.show()
    return cross_corr

cross_corr_values = plot_cross_correlation(signal1, signal2)
print("Çapraz Korelasyon (Cross-Correlation):", cross_corr_values)

### 4. Trend Analizi (Trend Features) ###
def extract_trend(signal):
    trend_slope, trend_intercept, r_value, p_value, std_err = stats.linregress(t, signal)
    trend_line = trend_intercept + trend_slope * t
    plt.figure(figsize=(10, 4))
    plt.plot(t, signal, label='Orijinal Sinyal')
    plt.plot(t, trend_line, 'r--', label='Trend Çizgisi')
    plt.title("Trend Analizi")
    plt.xlabel("Zaman")
    plt.ylabel("Genlik")
    plt.legend()
    plt.grid()
    plt.show()
    return trend_slope, trend_intercept

trend_slope, trend_intercept = extract_trend(signal1)
print(f"Trend Eğim (Slope): {trend_slope:.4f}, Kesim Noktası (Intercept): {trend_intercept:.4f}")
