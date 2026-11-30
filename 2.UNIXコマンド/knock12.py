N = 10

with open('popular-names.txt', encoding='utf-8') as f:
    lines = f.readlines()
for line in lines[-N:]:
    print(line, end='')

#!tail -n 10 popular-names.txt

