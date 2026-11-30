N = 10
with open('popular-names.txt',encoding='utf-8') as f:
  for i, line in enumerate(f):
    if i >= N:
      break
    print(line, end='')

#!head -n 10 popular-names.txt

