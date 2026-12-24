from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report

# Veri setini yükle
iris = load_iris()
X = iris.data
y = iris.target

# Eğitim ve test seti
X_train, X_test, y_train, y_test = train_test_split(X, y, 
                                                    test_size=0.3, 
                                                    random_state=42)

# Gradient Boosting Modeli
model = GradientBoostingClassifier(n_estimators=100, 
                                   learning_rate=0.1, 
                                   max_depth=3, 
                                   random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("Doğruluk Skoru:", accuracy_score(y_test, y_pred))
print("\nSınıflandırma Raporu:")
print(classification_report(y_test, y_pred))
