# -*- coding: utf-8 -*-


s = "Hi He Lied Because Boron Could Not Oxidize Fluorine. New Nations Might Also Sign Peace Security Clause. Arthur King Can."

one_char = {1, 5, 6, 7, 8, 9, 15, 16, 19}

result = {}
for i, word in enumerate(s.split(), start=1):
    key = word[:1] if i in one_char else word[:2]
    result[key] = i
print(result)