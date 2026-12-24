from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Veri setini yükle
data = load_iris()
X, y = data.data, data.target

# Veriyi eğitim ve test olarak böl
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42)

# Modeli oluştur
clf = DecisionTreeClassifier(criterion="gini", 
                             max_depth=3, 
                             random_state=42)
clf.fit(X_train, y_train)

# Tahmin
y_pred = clf.predict(X_test)

# Performans değerlendirmesi
print("\nAccuracy:", accuracy_score(y_test, y_pred), "\n")

# Karar ağacını görselleştirmek
print(export_text(clf, feature_names=data.feature_names))
