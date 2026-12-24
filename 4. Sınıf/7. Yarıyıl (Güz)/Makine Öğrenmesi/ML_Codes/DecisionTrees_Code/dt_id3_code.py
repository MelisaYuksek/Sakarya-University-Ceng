import numpy as np
import pandas as pd

# Entropi Hesaplama
def entropy(target_column):
    values, counts = np.unique(target_column, return_counts=True)
    probabilities = counts / counts.sum()
    return -sum(probabilities * np.log2(probabilities))

# Bilgi Kazancı Sürekli Veriler İçin
def information_gain_continuous(data, attribute, threshold, target):
    total_entropy = entropy(data[target])
    left_split = data[data[attribute] <= threshold]
    right_split = data[data[attribute] > threshold]
    weighted_entropy = (
        (len(left_split) / len(data)) * entropy(left_split[target]) +
        (len(right_split) / len(data)) * entropy(right_split[target])
    )
    return total_entropy - weighted_entropy

# Bilgi Kazancı Kategorik Veriler İçin
def information_gain_categorical(data, attribute, target):
    total_entropy = entropy(data[target])
    values, counts = np.unique(data[attribute], return_counts=True)
    weighted_entropy = sum(
        (counts[i] / sum(counts)) * entropy(data[data[attribute] == values[i]][target])
        for i in range(len(values))
    )
    return total_entropy - weighted_entropy

# Sürekli Veriler İçin En İyi Eşik Değerini Bulma
def best_threshold(data, attribute, target):
    unique_values = sorted(data[attribute].unique())
    max_gain = -np.inf
    best_split = None
    for i in range(len(unique_values) - 1):
        threshold = (unique_values[i] + unique_values[i + 1]) / 2
        gain = information_gain_continuous(data, attribute, threshold, target)
        if gain > max_gain:
            max_gain = gain
            best_split = threshold
    return best_split, max_gain

# En İyi Özelliği ve Eşik Değerini Seçme
def best_feature_to_split(data, target):
    features = data.columns.drop(target)
    best_gain = -np.inf
    best_feature = None
    best_threshold_value = None

    for feature in features:
        if data[feature].dtype in ['float64', 'int64']:  # Sürekli veri
            threshold, gain = best_threshold(data, feature, target)
            if gain > best_gain:
                best_gain = gain
                best_feature = feature
                best_threshold_value = threshold
        else:  # Kategorik veri
            gain = information_gain_categorical(data, feature, target)
            if gain > best_gain:
                best_gain = gain
                best_feature = feature

    return best_feature, best_threshold_value

# Karar Ağacı Oluşturma
def id3(data, target, depth=0, max_depth=None):
    if len(np.unique(data[target])) == 1:
        return np.unique(data[target])[0]
    if max_depth is not None and depth >= max_depth:
        return data[target].mode()[0]

    best_feature, best_threshold_value = best_feature_to_split(data, target)
    if best_feature is None:
        return data[target].mode()[0]

    tree = {best_feature: {}}

    if best_threshold_value is not None:  # Sürekli veri
        left_split = data[data[best_feature] <= best_threshold_value]
        right_split = data[data[best_feature] > best_threshold_value]
        tree[best_feature][f"<= {best_threshold_value}"] = id3(left_split, target, depth + 1, max_depth)
        tree[best_feature][f"> {best_threshold_value}"] = id3(right_split, target, depth + 1, max_depth)
    else:  # Kategorik veri
        for value in np.unique(data[best_feature]):
            subset = data[data[best_feature] == value]
            tree[best_feature][value] = id3(subset, target, depth + 1, max_depth)

    return tree

# Tahmin Fonksiyonu
def predict(query, tree):
    for feature, branches in tree.items():
        for condition, subtree in branches.items():
            if "<=" in condition or ">" in condition:  # Sürekli veri
                threshold = float(condition.split(" ")[1])
                if "<=" in condition and query[feature] <= threshold:
                    if isinstance(subtree, dict):
                        return predict(query, subtree)
                    else:
                        return subtree
                elif ">" in condition and query[feature] > threshold:
                    if isinstance(subtree, dict):
                        return predict(query, subtree)
                    else:
                        return subtree
            else:  # Kategorik veri
                if query[feature] == condition:
                    if isinstance(subtree, dict):
                        return predict(query, subtree)
                    else:
                        return subtree

# Sürekli Veri ve Kategorik Veri ile örnek kullanımı

# Sürekli veri örneği: Iris veri seti
from sklearn.datasets import load_iris
iris = load_iris()
data_continuous = pd.DataFrame(iris.data, columns=iris.feature_names)
data_continuous['target'] = iris.target

tree_continuous = id3(data_continuous, 'target', max_depth=3)
print("ID3 Karar Ağacı (Sürekli Veriler):")
print(tree_continuous)

query_continuous = {'sepal length (cm)': 5.5, 'sepal width (cm)': 3.0, 'petal length (cm)': 4.5, 'petal width (cm)': 1.5}
prediction_continuous = predict(query_continuous, tree_continuous)
print("Tahmin (Sürekli Veri):", iris.target_names[prediction_continuous], '\n\n')


# Kategorik veri örneği
data_categorical = pd.DataFrame({
    'Outlook': ['Sunny', 'Overcast', 'Rain', 'Sunny', 'Sunny', 'Overcast', 'Rain', 'Rain', 'Sunny', 'Sunny'],
    'Temperature': ['Hot', 'Hot', 'Mild', 'Cool', 'Cool', 'Cool', 'Mild', 'Cool', 'Mild', 'Hot'],
    'Humidity': ['High', 'High', 'High', 'Normal', 'Normal', 'Normal', 'High', 'Normal', 'Normal', 'High'],
    'Windy': ['False', 'True', 'False', 'False', 'True', 'True', 'False', 'True', 'False', 'True'],
    'PlayTennis': ['No', 'Yes', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'No', 'Yes', 'No']
})

tree_categorical = id3(data_categorical, 'PlayTennis', max_depth=3)
print("ID3 Karar Ağacı (Kategorik Veriler):")
print(tree_categorical)

query_categorical = {'Outlook': 'Sunny', 'Temperature': 'Hot', 'Humidity': 'High', 'Windy': 'False'}
prediction_categorical = predict(query_categorical, tree_categorical)
print("Tahmin (Kategorik Veri):", prediction_categorical)
