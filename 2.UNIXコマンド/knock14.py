N = 10

with open('popular-names.txt', encoding='utf-8') as f:
    for i, line in enumerate(f):
        if i >= N:
            break
        cols = line.rstrip('\n').split('\t')
        print(cols[0])

#!head -n 10 popular-names.txt | cut -f 1