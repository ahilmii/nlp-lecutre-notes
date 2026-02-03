# -*- coding: utf-8 -*-


"""
Created on Sun Jan 25 18:39:20 2026

@author: Ahmet Hilmi
"""

#boşlukları kaldır
text = "Hello,      World!   2035."
print(text)

cleaned_text1 = " ".join(text.split())
print(cleaned_text1)


# küçük harfe çevir
cleaned_text1 = cleaned_text1.lower()
print(cleaned_text1)


# noktalamayı kaldırmak
#tablo = str.maketrans("abc", "123") --> a->1 b->2 c->3
#kaynak ve hedef string’lerinin uzunlukları eşit olmak zorunda.
#metin = "abcde" ---> str.maketrans("abc", "123")
# çıktı 123de

# str.maketrans(x, y, z) → x -> değiştirilecek y->yerlerine geçecek z-> silinecek

import string

cleaned_text1 = cleaned_text1.translate(str.maketrans("", "", string.punctuation))
print(cleaned_text1)


#o<el karakterleri kaldier

import re

ozel_karakter = "Hello, World! 2025@#_" 
cleaned_text2 = re.sub(r"[^A-Za-z0-9\s]", "", ozel_karakter)
print(cleaned_text2)

#yazım hatalarını düzelt
from textblob import TextBlob

text = "hellio wirld"
cleaned_text3 = TextBlob(text).correct()
print("cleanedtext3", cleaned_text3)












