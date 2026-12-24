# OpenCV'nin bazı sürümlerinde SURF (Speeded-Up Robust Features) algoritması, 
# patentli olduğu için varsayılan olarak devre dışı bırakılmıştır.
# opencv-contrib-python sürümünü yükleyerek SURF fonksiyonuna erişim sağlanabilir.
# pip uninstall opencv-python
# pip install opencv-contrib-python

import cv2
import matplotlib.pyplot as plt
from skimage.feature import hog

# Örnek bir görüntü yükleme
image_url = "renk_ozellikleri.png"
image = cv2.imread(image_url, cv2.IMREAD_GRAYSCALE)  # Gri ölçekli yükleme

plt.figure(figsize=(10, 6))

# 1. HOG (Histogram of Oriented Gradients)
def extract_hog_features(image):
    hog_features, hog_image = hog(image, orientations=9, pixels_per_cell=(8, 8),
                                  cells_per_block=(2, 2), block_norm='L2-Hys', visualize=True)
    return hog_features, hog_image

hog_features, hog_image = extract_hog_features(image)
plt.subplot(2, 2, 1)
plt.imshow(hog_image, cmap='gray')
plt.title('HOG Özellikleri')
plt.axis('off')

# 2. ORB (Oriented FAST and Rotated BRIEF)
def extract_orb_features(image):
    orb = cv2.ORB_create(nfeatures=500)
    keypoints, descriptors = orb.detectAndCompute(image, None)
    image_with_keypoints = cv2.drawKeypoints(image, keypoints, None, color=(0, 255, 0))
    return keypoints, descriptors, image_with_keypoints

keypoints_orb, descriptors_orb, orb_image = extract_orb_features(image)
plt.subplot(2, 2, 2)
plt.imshow(orb_image, cmap='gray')
plt.title('ORB Anahtar Noktaları')
plt.axis('off')

# 3. SIFT (Scale-Invariant Feature Transform)
def extract_sift_features(image):
    sift = cv2.SIFT_create()
    keypoints, descriptors = sift.detectAndCompute(image, None)
    image_with_keypoints = cv2.drawKeypoints(image, keypoints, None, color=(255, 0, 0))
    return keypoints, descriptors, image_with_keypoints

keypoints_sift, descriptors_sift, sift_image = extract_sift_features(image)
plt.subplot(2, 2, 3)
plt.imshow(sift_image, cmap='gray')
plt.title('SIFT Anahtar Noktaları')
plt.axis('off')

# 4. SURF (Speeded-Up Robust Features)
# SURF algoritması OpenCV'de bazı sürümlerde kapalı olabilir.
def extract_surf_features(image):
    surf = cv2.xfeatures2d.SURF_create(hessianThreshold=400)
    keypoints, descriptors = surf.detectAndCompute(image, None)
    image_with_keypoints = cv2.drawKeypoints(image, keypoints, None, color=(0, 0, 255))
    return keypoints, descriptors, image_with_keypoints
try:
    keypoints_surf, descriptors_surf, surf_image = extract_surf_features(image)
    plt.subplot(2, 2, 4)
    plt.imshow(surf_image, cmap='gray')
    plt.title('SURF Anahtar Noktaları')
    plt.axis('off')
except:
    print("SURF özelliği OpenCV sürümünüzde desteklenmiyor.")

plt.tight_layout()
plt.show()
