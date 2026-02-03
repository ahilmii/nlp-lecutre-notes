# -*- coding: utf-8 -*-
"""
Created on Tue Jan 27 09:57:24 2026

@author: Ahmet Hilmi
"""

from sklearn.feature_extraction.text import CountVectorizer

#veri seti oluştur
documents = ["kedi bahçede uyuyor", "kedi evde uyuyor"]
documents2 = ["ahmet bahçede uyuyor", "ahmet evde uyuyor"]


#vectorizer tanımla
vectorizer = CountVectorizer()
vectorizer2 = CountVectorizer()

# Boş bir "Kelime Sayıcı" nesnesi oluştururuz. Bu nesne, metinleri gördüğünde 
# onları nasıl parçalayacağını ve nasıl sayacağını bilen kurallar setidir.


#metni sayısal vektörlere çevir
X = vectorizer.fit_transform(documents)
Y = vectorizer2.fit_transform(documents2)


"""
Fit (Öğrenme): Tüm belgeleri tarar, benzersiz kelimeleri bulur ve bunları 
alfabetik sıraya dizer. Bu senin sözlüğündür.

Transform (Dönüştürme): Her bir belgeyi bu sözlüğe göre sayar. Örneğin ilk cümle 
için: "bahçede" var mı? Evet (1). "evde" var mı? Hayır (0). "kedi" var mı? Evet 
(1). "uyuyor" var mı? Evet (1). Sonuç: [1, 0, 1, 1].
"""

 
ozellik = vectorizer2.get_feature_names_out()
#kelime kümesi oluşturma
feature_names = vectorizer.get_feature_names_out()
# çıktı  ["bahçede", "evde", "kedi", "uyuyor"]


#vektör temsili
vektor_temsili = X.toarray()
"""
Scikit-learn, hafızayı (RAM) verimli kullanmak için bu verileri "Sparse Matrix" 
(çoğu sıfır olan matris) formatında saklar. Bu metodla veriyi bizim okuyabileceğimiz
standart bir diziye (Numpy array) çeviririz.
"""

"""
vektor_temsili:
    [[1 0 1 1]
     [0 1 1 1]]
"""

"""
3. Python hangi sözlüğü kullanacağını nasıl biliyor?
Buradaki sihir self (kendi) kavramındadır. Sen vectorizer.fit_transform(documents) 
dediğinde, vectorizer nesnesinin içine gizli bir sözlük (vocabulary_) kaydedilir.

Aynı dosyada 10 tane farklı vectorizer tanımlayabilirsin: v1, v2, v3...
Her biri kendi fit işlemini yaptığında, kendi içindeki sözlüğü günceller.
v1.get_feature_names_out() dediğinde, Python sadece v1 isimli nesnenin (instance) 
hafızasına bakar. Diğer sözlüklerle karışmaz.
"""






