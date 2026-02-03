import pandas as pd
import re
from sklearn.feature_extraction.text import TfidfVectorizer
import nltk
from nltk.corpus import stopwords
nltk.download("stopwords")
stop_words_eng = set(stopwords.words("english"))

df = pd.read_csv("sms_spam.csv")


# veri temizleme
def clean_text(text):
    
    #kucuk harf
    text = text.lower()

    #rakamları temizle
    text = re.sub(r"\d+", "", text)
    
    #ozel karakterlerin kaldırılması
    text = re.sub(r"[^\w\s]", "", text)
    
    text = text.split()
    
    text = " ".join([word for word in text if word.lower() not in stop_words_eng])
    
    #kısa kelimelerin temizlenmesi
    # text = " ".join([word for word in text.split() if len(word) > 2])
    
    return text


cleaned_doc = df["text"].apply(clean_text)

# tf-idf
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(cleaned_doc)

"""
1. Aşama: Üretim Hattı (fit_transform)Sen vectorizer.fit_transform(cleaned_doc) komutunu çalıştırdığında, 
scikit-learn arka planda senin için şu ağır işçiliği zaten yaptı:
    TF (Term Frequency): Her kelimenin her mesajdaki sıklığı hesaplandı.
    IDF (Inverse Document Frequency): Her kelimenin tüm veri setindeki "nadirliği" ölçüldü.
    L2 Normalizasyonu: Her bir satırın (her bir SMS'in) vektör boyutu 1 olacak şekilde ölçeklendi.
    Bu aşama bittiğinde, elindeki X matrisinin içindeki her bir hücre (örneğin $0.349$ veya $0.577$), 
    o karmaşık TF-IDF formüllerinden geçmiş ve L2 ile normalize edilmiş nihai puanlardır.
"""




# kelime kümesini incele
feature_names = vectorizer.get_feature_names_out()
tfidf_score = X.mean(axis = 0).A1 
"""
Senin yazdığın X.mean(axis=0) satırı ise, bu üretilmiş ve normalize edilmiş veriler üzerinde yapılan bir analizdir.

Neden Aritmetik Ortalama? TF-IDF bize bir kelimenin tek bir mesajdaki önemini verir. 
Ancak biz SMS veri setinin genelinde "Hangi kelime daha önemli?" sorusuna yanıt arıyoruz.

Matematiksel Mantık: Her mesajdaki (satırdaki) normalize edilmiş TF-IDF puanlarını topluyoruz 
ve mesaj sayısına bölüyoruz.

"""





# tf idf skorlarnı içeren df
df_tfidf = pd.DataFrame({"word": feature_names, "tfidf_score": tfidf_score})


# skorları sırala
df_tfidf_sorted = df_tfidf.sort_values(by = "tfidf_score", ascending=False)
print(df_tfidf_sorted.head(10))












