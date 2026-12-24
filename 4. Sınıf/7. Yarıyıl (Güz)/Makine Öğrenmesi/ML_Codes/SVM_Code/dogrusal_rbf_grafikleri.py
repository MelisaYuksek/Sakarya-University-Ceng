import numpy as np
import matplotlib.pyplot as plt
from sklearn.svm import SVC
from sklearn.datasets import make_classification

# İki boyutlu bir veri seti oluşturma
X, y = make_classification(
    n_features=2, n_classes=2, n_informative=2, 
    n_redundant=0, random_state=42, n_clusters_per_class=1
)

# SVM modelleri: Doğrusal ve RBF çekirdek
linear_svm = SVC(kernel="linear", C=1.0).fit(X, y)
rbf_svm = SVC(kernel="rbf", C=1.0, gamma=0.5).fit(X, y)

# Karar sınırlarını çizmek için meshgrid oluşturma
x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
xx, yy = np.meshgrid(np.linspace(x_min, x_max, 500), 
                     np.linspace(y_min, y_max, 500))

# Karar fonksiyonu
Z_linear = linear_svm.decision_function(np.c_[xx.ravel(), yy.ravel()])
Z_rbf = rbf_svm.decision_function(np.c_[xx.ravel(), yy.ravel()])

# Karar sınırlarını yeniden şekillendirme
Z_linear = Z_linear.reshape(xx.shape)
Z_rbf = Z_rbf.reshape(xx.shape)

# Grafik 1: Doğrusal Çekirdek
plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.contourf(xx, yy, 
             Z_linear, 
             levels=np.linspace(Z_linear.min(), Z_linear.max(), 50), 
             cmap=plt.cm.coolwarm, alpha=0.8)
plt.scatter(X[:, 0], X[:, 1], c=y, cmap=plt.cm.Paired, edgecolors="k")
plt.contour(xx, yy, Z_linear, levels=[0], colors="k", linestyles="--")
plt.title("SVM - Doğrusal Çekirdek")
plt.xlabel("Özellik 1")
plt.ylabel("Özellik 2")

# Grafik 2: RBF Çekirdek
plt.subplot(1, 2, 2)
plt.contourf(xx, yy, Z_rbf, 
             levels=np.linspace(Z_rbf.min(), Z_rbf.max(), 50), 
             cmap=plt.cm.coolwarm, alpha=0.8)
plt.scatter(X[:, 0], X[:, 1], c=y, cmap=plt.cm.Paired, edgecolors="k")
plt.contour(xx, yy, Z_rbf, levels=[0], colors="k", linestyles="--")
plt.title("SVM - RBF Çekirdek")
plt.xlabel("Özellik 1")
plt.ylabel("Özellik 2")

plt.tight_layout()
plt.show()
