with open('popular-names.txt', encoding='utf-8') as f:
    lines = f.readlines()

lines.sort(key=lambda line: int(line.split('\t')[2]), reverse=True)

for line in lines[:10]:
    print(line, end='')

#!sort -t $'\t' -k 3,3nr popular-names.txt | head -n 10