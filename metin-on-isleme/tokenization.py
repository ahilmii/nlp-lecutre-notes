# -*- coding: utf-8 -*-
"""
Created on Sun Jan 25 23:11:00 2026

@author: Ahmet Hilmi
"""

import nltk
nltk.download("punkt")
nltk.download("punkt_tab")

text = "Hello, World! How are you? Hello hi..."


word_tokens = nltk.word_tokenize(text)
sentence_tokenize = nltk.sent_tokenize(text)















