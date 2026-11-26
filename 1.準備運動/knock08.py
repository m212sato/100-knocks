# -*- coding: utf-8 -*-


def cipher(s):
    return "".join(chr(219 - ord(ch)) if "a" <= ch <= "z" else ch for ch in s)


message = "Hello, World! This is a secret message."

encrypted = cipher(message)
decrypted = cipher(encrypted)

print("元のメッセージ:", message)
print("暗号化:", encrypted)
print("復号化:", decrypted)
print("一致:", message == decrypted)