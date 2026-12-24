import numpy as np
import pandas as pd
from math import log2

# Entropi Hesaplama
def entropy(target_column):
    values, counts = np.unique(target_column, return_counts=True)
    probabilities = counts / counts.sum()
    return -sum(probabilities * np.log2(probabilities))

# Bilgi Kazancı Hesaplama
def information_gain(data, attribute, threshold, target):
    total_entropy = entropy(data[target])
    left_split = data[data[attribute] <= threshold]
    right_split = data[data[attribute] > threshold]
    weighted_entropy = (
        (len(left_split) / len(data)) * entropy(left_split[target]) +
        (len(right_split) / len(data)) * entropy(right_split[target])
    )
    return total_entropy - weighted_entropy

# Bilgi Oranı Hesaplama
def gain_ratio(data, attribute, threshold, target):
    ig = information_gain(data, attribute, threshold, target)
    left_split = data[data[attribute] <= threshold]
    right_split = data[data[attribute] > threshold]
    split_info = -(
        (len(left_split) / len(data)) * log2(len(left_split) / len(data)) +
        (len(right_split) / len(data)) * log2(len(right_split) / len(data))
    )
    return ig / split_info if split_info != 0 else 0

# Sürekli Veriler İçin En İyi Eşik Değerini Bulma
def best_threshold(data, attribute, target):
    unique_values = sorted(data[attribute].unique())
    max_gain_ratio = -np.inf
    best_split = None
    for i in range(len(unique_values) - 1):
        threshold = (unique_values[i] + unique_values[i + 1]) / 2
        gain = gain_ratio(data, attribute, threshold, target)
        if gain > max_gain_ratio:
            max_gain_ratio = gain
            best_split = threshold
    return best_split, max_gain_ratio

# En İyi Özelliği ve Eşik Değerini Seçme
def best_feature_to_split(data, target):
    features = data.columns.drop(target)
    best_gain_ratio = -np.inf
    best_feature = None
    best_threshold_value = None

    for feature in features:
        if data[feature].dtype in ['float64', 'int64']:
            threshold, gain = best_threshold(data, feature, target)
            if gain > best_gain_ratio:
                best_gain_ratio = gain
                best_feature = feature
                best_threshold_value = threshold

    return best_feature, best_threshold_value

# Karar Ağacı Oluşturma
def c45(data, target, depth=0, max_depth=None):
    if len(np.unique(data[target])) == 1:
        return np.unique(data[target])[0]
    if max_depth is not None and depth >= max_depth:
        return data[target].mode()[0]
    
    best_feature, best_threshold_value = best_feature_to_split(data, target)
    if best_feature is None:
        return data[target].mode()[0]

    tree = {best_feature: {}}
    left_split = data[data[best_feature] <= best_threshold_value]
    right_split = data[data[best_feature] > best_threshold_value]

    tree[best_feature][f"<= {best_threshold_value}"] = c45(left_split, target, depth + 1, max_depth)
    tree[best_feature][f"> {best_threshold_value}"] = c45(right_split, target, depth + 1, max_depth)

    return tree

# Post-Pruning (Sonradan Budama)
def prune(tree, data, target):
    if not isinstance(tree, dict):
        return tree

    # Özellik ve dallar
    feature = list(tree.keys())[0]
    branches = tree[feature]

    for condition in branches.keys():
        # Eşik değeri (threshold) ayrıştırılır
        threshold = float(condition.split(" ")[1])

        # Subset doğru şekilde filtrelenir
        if "<=" in condition:
            subset = data[data[feature] <= threshold]
        else:
            subset = data[data[feature] > threshold]

        branches[condition] = prune(branches[condition], subset, target)

    # Budama kontrolü: Yaprak düğüme dönüştürme
    leaf_values = []
    for condition, branch in branches.items():
        if not isinstance(branch, dict):
            leaf_values.append(branch)

    if len(leaf_values) == len(branches):  # Eğer tüm alt dallar yapraksa
        majority_class = data[target].mode()[0]
        tree_error = sum(data[target] != majority_class)  # Tüm veri seti için hata
        branches_error = sum(
            [sum(subset[target] != value) for condition, value in branches.items()]
        )
        if tree_error <= branches_error:
            return majority_class

    return tree


# Tahmin Fonksiyonu
def predict(query, tree):
    for feature, branches in tree.items():
        for condition, subtree in branches.items():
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


from sklearn.datasets import load_iris
iris = load_iris()
data = pd.DataFrame(iris.data, columns=iris.feature_names)
data['target'] = iris.target

tree = c45(data, 'target', max_depth=5)
print("C4.5 Karar Ağacı (Budamadan Önce):")
print(tree)

tree = prune(tree, data, 'target')
print("C4.5 Karar Ağacı (Budamadan Sonra):")
print(tree)

query = {'sepal length (cm)': 5.5, 'sepal width (cm)': 3.0, 'petal length (cm)': 4.5, 'petal width (cm)': 1.5}
prediction = predict(query, tree)
print("Tahmin:", iris.target_names[prediction])
