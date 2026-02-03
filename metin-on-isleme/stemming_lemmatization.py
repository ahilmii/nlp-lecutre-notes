# -*- coding: utf-8 -*-
"""
Created on Sun Jan 25 23:48:21 2026

@author: Ahmet Hilmi
"""

import nltk

nltk.download("wordnet") # --> lemmatization için
from nltk.stem import PorterStemmer # --> stemming için

stemmer = PorterStemmer()

words = ["running", "runner", "ran", "runs", "better", "go", "went"]
stems = [stemmer.stem(w) for w in words]
print(f"Stems: {stems}")

#lemmatization
from nltk.stem import WordNetLemmatizer

lemmatizer = WordNetLemmatizer()
lemmas = [lemmatizer.lemmatize(w, pos="v") for w in words ]
print(f"Lemmas {lemmas}")












