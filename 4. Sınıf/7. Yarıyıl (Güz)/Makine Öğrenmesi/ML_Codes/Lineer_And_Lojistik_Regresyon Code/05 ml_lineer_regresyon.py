import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# Veri oluşturma (örnek olarak rastgele bir veri seti)
np.random.seed(0)
X = 2 * np.random.rand(100, 1)
y = 4 + 3 * X + np.random.randn(100, 1)

print("X veriseti ilk 5 örneği\n",X[:5])
print("y veriseti ilk 5 örneği\n",y[:5])

# Eğitim ve test verisine ayırma
X_train, X_test, y_train, y_test = train_test_split(X, y, 
                                                    test_size=0.2, 
                                                    random_state=42)

# Model oluşturma ve eğitme
model = LinearRegression()
model.fit(X_train, y_train)

# Tahmin yapma
y_pred = model.predict(X_test)

# Sonuçları görselleştirme
plt.scatter(X_test, y_test, color='blue', label='Gerçek Değerler')
plt.plot(X_test, y_pred, color='red', label='Tahminler')
plt.xlabel('X Değeri')
plt.ylabel('Y Değeri')
plt.title('Lineer Regresyon')
plt.legend()
plt.show()

# MSE hesaplama
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse:.2f}")
