import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB, BernoulliNB
from sklearn.metrics import accuracy_score, classification_report

# 1. Veri Yükleme 
# https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset
# Kaggle.com adresinden indirebilirsiniz.
data = pd.read_csv("spam.csv", encoding='latin-1')
print(data.head())

# 2. Gereksiz sütunları temizleme
# Sadece 'v1' ve 'v2' sütunlarını kullanıyoruz (Etiket ve Mesaj)
data = data[['v1', 'v2']]
# Sütun isimlerini yeniden adlandırıyoruz
data.columns = ['etiket', 'mesaj']

# Etiketleri sayısal hale çevirme
data['etiket'] = data['etiket'].map({'ham': 0, 'spam': 1})

# 3. Veri vektörleştirme işlemi yapılıyor
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(data['mesaj'])
y = data['etiket']

# 4. Eğitim ve Test Seti Ayırma
(X_train, X_test, 
 y_train, y_test) = train_test_split(X, y, 
                                     test_size=0.3, 
                                     random_state=42)

# 5. Multinomial Naïve Bayes Modeli
model = MultinomialNB()
model.fit(X_train, y_train)
y_pred_m = model.predict(X_test)

print("Multinomial Doğruluk Skoru:", accuracy_score(y_test, y_pred_m))
print("\nMultinomial Sınıflandırma Raporu:")
print(classification_report(y_test, y_pred_m))

# 5. Bernoulli Naïve Bayes Modeli
model = BernoulliNB()
model.fit(X_train, y_train)
y_pred_b = model.predict(X_test)

print("Bernoulli Doğruluk Skoru:", accuracy_score(y_test, y_pred_b))
print("\nBernoulli Sınıflandırma Raporu:")
print(classification_report(y_test, y_pred_b))
