import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, classification_report

# 1. Veri Yükleme
data = pd.read_csv("spam.csv", encoding='latin-1')
# Gereksiz sütunları temizleme
data = data[['v1', 'v2']]
data.columns = ['etiket', 'mesaj']
data['etiket'] = data['etiket'].map({'ham': 0, 'spam': 1})

# 2. Mesaj uzunluğunu bir özellik olarak kullanmak için
# Diğer özellikler (büyük harflerin oranı, sayıların kullanımı) 
# eklenerek daha zengin bir sürekli veri seti oluşturulabilir.
data['MessageLength'] = data['mesaj'].apply(len)

# Özellik ve etiket ayrımı
X = data[['MessageLength']].values  # mesaj uzunluğu
y = data['etiket'].values

# 3. Eğitim ve Test Seti Ayırma
(X_train, X_test, 
 y_train, y_test) = train_test_split(X, y,
                                     test_size=0.3,
                                     random_state=42)
# 4. Gaussian Naïve Bayes Modeli
model = GaussianNB()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("Doğruluk Skoru:", accuracy_score(y_test, y_pred))
print("\nSınıflandırma Raporu:")
print(classification_report(y_test, y_pred, zero_division=0))

'''
Bu kodda hatalar olacaktır. Bu hata, sınıflandırıcı modelin 
test setindeki bir etiketi hiç tahmin edememesi durumunda ortaya çıkar. 
Bu durumda precision ve recall değerleri hesaplanamaz 
ve bu nedenle UndefinedMetricWarning uyarısı alınır. 
Bunun temel nedeni; Veri dengesizliği ve özelliklerin yeterince ayrıştırıcı olmamasıdır.
Diğer özellikler (büyük harflerin oranı, sayıların kullanımı) 
gibi özellikler eklenerek daha zengin bir sürekli veri seti oluşturulabilir.

Ayrıca classification_report'a zero_division=0 eklenerek 
hata elimine edilebilir. zero_division=1'de yapılabilir.
'''