import numpy as np
import matplotlib.pyplot as plt
from skimage import feature, io, color
from skimage.feature import graycomatrix, graycoprops
from skimage.filters import gabor

# Örnek bir görüntü yükleme
image_url = "renk_ozellikleri.png"
image = io.imread(image_url)
image = image[:, :, :3] # Görüntüyü sadece RGB kanallarına indirgeme
image_gray = color.rgb2gray(image)  # Görüntüyü gri tonlamaya çevirme

plt.figure(figsize=(8, 8))
plt.subplot(3, 2, 1)
plt.imshow(image_gray, cmap='gray')
plt.title("Orijinal Görüntü (Gri)")
plt.axis('off')

# 1. LBP (Local Binary Patterns)
def extract_lbp_features(image):
    lbp = feature.local_binary_pattern(image, P=8, R=1, method="uniform")
    (hist, _) = np.histogram(lbp.ravel(), bins=np.arange(0, 10), range=(0, 10))
    hist = hist.astype("float")
    hist /= (hist.sum() + 1e-7)  # Normalize etme
    return lbp, hist

lbp_image, lbp_hist = extract_lbp_features(image_gray)
print("LBP Histogram Özellikleri:", lbp_hist)

plt.subplot(3, 2, 2)
plt.imshow(lbp_image, cmap='gray')
plt.title("LBP Özellikleri")
plt.axis('off')

# 2. GLCM (Gray Level Co-occurrence Matrix)
def extract_glcm_features(image):
    image_uint8 = (image * 255).astype('uint8')  # Gri görüntüyü 8-bit formata dönüştürme
    glcm = graycomatrix(image_uint8, distances=[1], angles=[0, np.pi/4, np.pi/2, 3*np.pi/4], symmetric=True, normed=True)
    contrast = graycoprops(glcm, 'contrast').mean()
    dissimilarity = graycoprops(glcm, 'dissimilarity').mean()
    homogeneity = graycoprops(glcm, 'homogeneity').mean()
    energy = graycoprops(glcm, 'energy').mean()
    correlation = graycoprops(glcm, 'correlation').mean()
    return glcm, [contrast, dissimilarity, homogeneity, energy, correlation]

glcm_matrix, glcm_features = extract_glcm_features(image_gray)
print("GLCM Özellikleri (Kontrast, Farklılık, Homojenlik, Enerji, Korelasyon):", glcm_features)

# 3. Gabor Filtreleri
def extract_gabor_features(image, frequency=0.6):
    gabor_magnitude_images = []
    for theta in range(4):  # 4 farklı yön için
        theta_rad = theta / 4. * np.pi
        filt_real, filt_imag = gabor(image, frequency=frequency, theta=theta_rad)
        magnitude = np.sqrt(filt_real**2 + filt_imag**2)
        gabor_magnitude_images.append(magnitude)
    return gabor_magnitude_images

gabor_images = extract_gabor_features(image_gray)

# Gabor filtrelerinin görselleştirilmesi
for i, gabor_image in enumerate(gabor_images, start=3):
    plt.subplot(3, 2, i)
    plt.imshow(gabor_image, cmap='gray')
    plt.title(f"Gabor Filtresi (Açı={i-3})")
    plt.axis('off')

plt.tight_layout()
plt.show()
