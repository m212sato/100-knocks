# -*- coding: utf-8 -*-


def ngram(seq, n):
    return [seq[i:i + n] for i in range(len(seq) - n + 1)]


X = set(ngram("paraparaparadise", 2))
Y = set(ngram("paragraph", 2))

print("X:", sorted(X))
print("Y:", sorted(Y))

print("和集合:", sorted(X | Y))
print("積集合:", sorted(X & Y))
print("差集合:", sorted(X - Y))

print("'se' in X:", "se" in X)
print("'se' in Y:", "se" in Y)