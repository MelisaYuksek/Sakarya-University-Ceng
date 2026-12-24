import numpy as np
import matplotlib.pyplot as plt

# Adım 1: Örnek veri oluşturma (karışık sinyaller)
np.random.seed(0)
n_samples = 2000
time = np.linspace(0, 8, n_samples)

# 2 bağımsız sinyal oluşturma
s1 = np.sin(2 * time)  # Sinüzoidal sinyal
s2 = np.sign(np.sin(3 * time))  # Kare dalga sinyali
S = np.c_[s1, s2]

# Sinyallere gürültü ekleme
S += 0.2 * np.random.normal(size=S.shape)

# Karıştırma matrisi
A = np.array([[1, 0.5], [0.5, 1]])

# Karışık sinyallerin oluşturulması
X = np.dot(S, A.T)

# Adım 2: Merkezi hale getirme
X_centered = X - X.mean(axis=0)

# Adım 3: Beyazlaştırma (Whitening)
cov = np.cov(X_centered, rowvar=False)
eigenvalues, eigenvectors = np.linalg.eigh(cov)
D = np.diag(1.0 / np.sqrt(eigenvalues))
X_white = np.dot(np.dot(eigenvectors, D), eigenvectors.T).dot(X_centered.T).T

# Adım 4: ICA'nın temel algoritması (FastICA benzeri bir optimizasyon)
def g(u):
    return np.tanh(u)

def g_derivative(u):
    return 1 - np.tanh(u) ** 2

def ica_manual(X, n_components, max_iter=1000, tol=1e-5):
    n_samples, n_features = X.shape
    W = np.zeros((n_components, n_features))

    # Her bir bağımsız bileşen için iterasyon
    for i in range(n_components):
        # Rastgele ağırlık vektörü başlatma
        w = np.random.rand(n_features)
        w /= np.sqrt((w ** 2).sum())

        # Newton yöntemi ile iteratif olarak w'yu bulma
        for _ in range(max_iter):
            w_old = w.copy()
            
            # Yeni w'yu hesaplama
            w_new = np.mean(X * g(np.dot(X, w))[:, np.newaxis], 
                            axis=0) - np.mean(g_derivative(np.dot(X, w))) * w
            
            # Yeni w'yu normalize etme
            w_new /= np.sqrt((w_new ** 2).sum())
            
            # Farkın toleranstan küçük olup olmadığını kontrol etme
            if np.abs(np.abs(np.dot(w_new, w_old)) - 1) < tol:
                break
            w = w_new

        W[i, :] = w

    # Bağımsız bileşenlerin elde edilmesi
    S_ica = np.dot(X, W.T)
    return S_ica, W

# Adım 5: ICA'yı manuel olarak uygulama
n_components = 2
S_ica, W_ica = ica_manual(X_white, n_components)

# Adım 6: Sonuçların görselleştirilmesi
plt.figure(figsize=(12, 8))

# Orijinal bağımsız sinyaller
plt.subplot(3, 1, 1)
plt.title("Orijinal Bağımsız Sinyaller")
plt.plot(S[:, 0], label="S1")
plt.plot(S[:, 1], label="S2")
plt.legend()

# Karışık sinyaller
plt.subplot(3, 1, 2)
plt.title("Karışık Sinyaller")
plt.plot(X[:, 0], label="Karışık Sinyal 1")
plt.plot(X[:, 1], label="Karışık Sinyal 2")
plt.legend()

# Manuel ICA ile elde edilen bağımsız bileşenler
plt.subplot(3, 1, 3)
plt.title("Manuel ICA ile Elde Edilen Bağımsız Bileşenler")
plt.plot(S_ica[:, 0], label="Tahmin Edilen S1")
plt.plot(S_ica[:, 1], label="Tahmin Edilen S2")
plt.legend()

plt.tight_layout()
plt.show()
