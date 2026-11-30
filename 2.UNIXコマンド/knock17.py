with open('popular-names.txt', encoding='utf-8') as f:
  names = {line.split('\t')[0] for line in f}

  print(len(names))

#!cut -f 1 popular-names.txt | sort | uniq | wc -l