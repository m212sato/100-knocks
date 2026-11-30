with open('popular-names.txt', encoding='utf-8') as f:
    count = sum(1 for line in f)

print(count)

#!wc -l popular-names.txt