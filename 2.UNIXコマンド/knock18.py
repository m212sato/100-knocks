from collections import Counter

with open('popular-names.txt', encoding='utf-8') as f:
    counter = Counter(line.split('\t')[0] for line in f)

for name, count in counter.most_common(10):
    print(count, name)

#!cut -f 1 popular-names.txt | sort | uniq -c | sort -nr | head -n 10