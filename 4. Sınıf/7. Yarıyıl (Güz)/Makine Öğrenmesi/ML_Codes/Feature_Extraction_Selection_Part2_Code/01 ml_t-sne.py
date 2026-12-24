import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.manifold import TSNE

# Adım 1: Iris veri setinin yüklenmesi
iris = load_iris()
X = iris.data
y = iris.target

# Adım 2: t-SNE'nin uygulanması
tsne = TSNE(n_components=2, random_state=0, 
            perplexity=30)
X_tsne = tsne.fit_transform(X)

# Adım 3: Sonuçların görselleştirilmesi
plt.figure(figsize=(8, 6))
for i in np.unique(y):
    plt.scatter(X_tsne[y == i, 0], X_tsne[y == i, 1], 
                label=iris.target_names[i])

plt.xlabel('t-SNE Component 1')
plt.ylabel('t-SNE Component 2')
plt.title('t-SNE on Iris Dataset')
plt.legend()
plt.show()
