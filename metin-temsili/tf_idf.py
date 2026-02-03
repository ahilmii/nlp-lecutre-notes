import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "kedi çok tatlı bir hayvandır",
    "kedi ve kuşlar çok tatlı hayvanlardır.",
    "inekler süt üretirler."
]


tfidf_vectorizer = TfidfVectorizer()

# metinleri sayısal hale çevir
X = tfidf_vectorizer.fit_transform(documents)

# kelime kümesini incele
feature_names = tfidf_vectorizer.get_feature_names_out()

# vektör temsili
vektor_temsili = X.toarray()
df_tfidf = pd.DataFrame(vektor_temsili, columns = feature_names)


# TF-IDF (Term Frequency-Inverse Document Frequency), bir kelimenin bir doküman 
#içindeki "değerini" veya "ayırt ediciliğini" ölçer.

"""
Bu değerler, o kelimenin ilgili doküman için ne kadar karakteristik (ayırt edici) olduğunu 
gösteren birer ağırlık (weight) değeridir.

Değer 0 ise: O kelime o cümlede hiç geçmiyor demektir.
Değer 1'e ne kadar yakınsa: O kelime o cümle için o kadar "özel" ve "anlamlı" bir kelimedir.

CountVectorizer'dan Farkı: Hatırlarsan CountVectorizer sadece sayıları (1, 2, 3...) veriyordu. 
TF-IDF ise kelimenin tüm veri setindeki yaygınlığına bakarak bir "puan" verir. "Ve", "bir", "çok" 
gibi her yerde geçen kelimelerin puanını düşürürken; "inekler" veya "süt" gibi sadece belirli cümlelerde 
geçen kelimelerin puanını yükseltir.


A. Aynı Satırdaki Eşitlik (TF ve IDF Uyumu)
0. index'li satırda "kedi", "tatlı" ve "çok" kelimelerinin 
puanları eşittir çünkü:
TF: Bu üç kelime de o cümlede birer kez geçiyor.
IDF: Bu üç kelime de tüm veri setinde (3 cümlenin 2'sinde) aynı yaygınlığa sahip.
Matematiksel olarak Puan = TF x IDF olduğu için girdileri aynı olan bu kelimelerin sonuç puanları 
da aynı çıkıyor.


Bir cümlede ne kadar çok farklı kelime varsa, her bir kelimeye düşen "puan payı" o kadar küçülür. 
1. satırda daha fazla kelime olduğu için, "kedi" kelimesine düşen pay 0. satıra göre biraz daha düşük 
(0.34 vs 0.39) kalmıştır.


2. index'li satırdaki "inekler", "süt" ve "üretirler" kelimelerinin puanlarının daha yüksek (0.57735) 
olduğunu görebilirsin. Bunun sebebi, o cümlenin çok kısa olması ve o kelimelerin tüm veri setinde sadece 
tek bir yerde geçerek çok yüksek bir "ayırt edicilik" (IDF) kazanmış olmasıdır.


"""













