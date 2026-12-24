from sklearn.svm import SVC
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Veri seti yükleme
data = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    data.data, data.target, test_size=0.3, random_state=42)

# SVM Modeli (RBF Kernel ile)
model = SVC(kernel='rbf', C=0.1, gamma=0.1)
model.fit(X_train, y_train)

# Tahmin ve performans raporu
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))
