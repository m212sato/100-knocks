import math

N = 10

with open('popular-names.txt', encoding='utf-8') as f:
    lines = f.readlines()

size = math.ceil(len(lines) / N)  # 1ファイルあたりの行数

for i in range(N):
    chunk = lines[i * size:(i + 1) * size]
    with open(f'split_py_{i:02d}.txt', 'w', encoding='utf-8') as out:
        out.writelines(chunk)

#!split -l 278 -d --additional-suffix=.txt popular-names.txt split_cmd_