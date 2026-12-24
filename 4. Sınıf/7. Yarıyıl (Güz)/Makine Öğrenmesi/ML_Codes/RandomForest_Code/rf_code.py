from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Veri seti yükleme
data = load_iris()
X, y = data.data, data.target

# Veri setini bölme
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

# Model oluşturma ve eğitme
model = RandomForestClassifier(
    n_estimators=100, max_depth=5, random_state=42)
model.fit(X_train, y_train)

# Tahmin ve doğruluk
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model doğruluğu: {accuracy:.2f}")
