# -*- coding: utf-8 -*-
"""
Created on Mon Jan 26 09:17:37 2026

@author: Ahmet Hilmi
"""


import nltk

from nltk.corpus import stopwords # ---> Bana 'stopwords' ile ilgili işlemleri yapmamı 
#sağlayacak olan kod bloklarını ve fonksiyonları (sınıfları, metodları) getir

# farklı dillerde en çok kullanılan stop words içeren veri seti
nltk.download("stopwords") # İnternetteki NLTK sunucularına git ve içinde farklı 
# dillerdeki binlerce gereksiz kelimenin bulunduğu gerçek veri dosyasını (text/json) bilgisayarıma indir

#ingilizce stop words analizi
stop_words_eng = set(stopwords.words("english"))
# print(stop_words_eng)

text = "There are some examples of handling stop words from some texts."
text_list = text.split()
filtered_words  = [word for word in text_list if word.lower() not in stop_words_eng]


#turkce stop words analizi
stop_words_tr = set(stopwords.words("turkish"))

metin = "merhaba arkadaşlar bugün çok güzel bir ders işliyoruz. Öyle değil mi"
metin_list = metin.split()
filtered_words_tr = [word for word in metin_list if word.lower() not in stop_words_tr]







