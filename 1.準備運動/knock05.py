# -*- coding: utf-8 -*-


def ngram(seq, n):
    return [seq[i:i + n] for i in range(len(seq) - n + 1)]


s = "I am an NLPer"
char_trigram = ngram(s, 3)
print(char_trigram)

word_bigram = ngram(s.split(), 2)
print(word_bigram)