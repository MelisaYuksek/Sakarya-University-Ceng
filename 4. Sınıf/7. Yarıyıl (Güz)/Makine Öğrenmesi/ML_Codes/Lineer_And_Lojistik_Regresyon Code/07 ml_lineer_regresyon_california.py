# Gerekli kütüphaneleri import ediyoruz
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# 1. California Housing veri setini yüklüyoruz
data = fetch_california_housing()
X = data.data  # Özellikler
y = data.target  # Hedef değişken (ev fiyatları)

# 2. Veri setini eğitim ve test olarak ayırıyoruz (80% eğitim, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Lineer Regresyon modeli oluşturuyor ve eğitiyoruz
model = LinearRegression()
model.fit(X_train, y_train)

# 4. Modeli kullanarak test verisi üzerinde tahmin yapıyoruz
y_pred = model.predict(X_test)

# 5. Model performansını MSE ve R² skorları ile değerlendiriyoruz
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

# Performans sonuçlarını yazdırıyoruz
print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"R² Score: {r2:.2f}")

# 6. Gerçek değerler ve tahmin edilen değerleri görselleştirme
plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, color='blue', edgecolors='k')
plt.plot([min(y_test), max(y_test)], [min(y_test), max(y_test)], color='red', linestyle='--')
plt.xlabel("Gerçek Değerler")
plt.ylabel("Tahmin Edilen Değerler")
plt.title("California Housing - Lineer Regresyon Tahmin Sonuçları")
plt.grid(True)
plt.show()
