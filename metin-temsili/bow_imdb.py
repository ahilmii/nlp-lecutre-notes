import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
import re
from collections import Counter


df = pd.read_csv("IMDB Dataset.csv")



#metin verilrini alalım
documents = df["review"]
labels = df["sentiment"]



#metin temizleme
def clean_text(text):
    
    #kucuk harf
    text = text.lower()

    #rakamları temizle
    text = re.sub(r"\d+", "", text)
    
    #ozel karakterlerin kaldırılması
    text = re.sub(r"[^\w\s]", "", text)
    
    #kısa kelimelerin temizlenmesi
    text = " ".join([word for word in text.split() if len(word) > 2])
    
    return text

cleaned_doc = [clean_text(row) for row in documents]



#vectorizer tanımla
vectorizer = CountVectorizer()


# metin -> sayısal hale getir
X = vectorizer.fit_transform(cleaned_doc[:75])


# kelime kümesi göster
feature_names = vectorizer.get_feature_names_out()

# vektör temsili göster
vektor_temsili = X.toarray()

df_bow = pd.DataFrame(vektor_temsili, columns = feature_names)


#kelime frekanslarını göster
word_counts = X.sum(axis = 0).A1 # A1 veri boyutunu 1 boyut düşürür.
word_freq   = dict( zip(feature_names, word_counts) ) 



most_common_five_words = Counter(word_freq).most_common(5) 
print(most_common_five_words)









