# Gerekli kütüphaneleri import ediyoruz
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import seaborn as sns

# 1. Iris veri setini yüklüyoruz
iris = load_iris()
X = iris.data  # Özellikler (sepal ve petal ölçümleri)
y = iris.target  # Hedef değişken (Türler)

# Sadece iki sınıfı (0 ve 1) kullanarak binary classification yapacağız
X = X[y != 2]
y = y[y != 2]

# 2. Veri setini eğitim ve test olarak ayırıyoruz (80% eğitim, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Lojistik Regresyon modeli oluşturuyor ve eğitiyoruz
model = LogisticRegression()
model.fit(X_train, y_train)

# 4. Modeli kullanarak test verisi üzerinde tahmin yapıyoruz
y_pred = model.predict(X_test)

# 5. Model performansını değerlendirme
print("Sınıflandırma Raporu:")
print(classification_report(y_test, y_pred))
print(f"Doğruluk Oranı: {accuracy_score(y_test, y_pred):.2f}")

# 6. Confusion Matrix oluşturma ve görselleştirme
conf_matrix = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(8, 6))
sns.heatmap(conf_matrix, annot=True, 
            fmt='d', cmap='Blues', 
            xticklabels=iris.target_names[:2], 
            yticklabels=iris.target_names[:2])
plt.title("Confusion Matrix")
plt.xlabel("Tahmin Edilen Sınıf")
plt.ylabel("Gerçek Sınıf")
plt.show()
