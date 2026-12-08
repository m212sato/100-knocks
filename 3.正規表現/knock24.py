#24
import json
import re

def load_uk_article(path="jawiki-country.json"):
    with open(path, encoding="utf-8") as f:
        for line in f:
            article = json.loads(line)
            if article["title"] == "イギリス":
                return article["text"]
    raise ValueError("イギリスの記事が見つかりません")

uk_text = load_uk_article()

pattern = re.compile(r"\[\[(?:File|ファイル):(.+?)(?:\||\]\])")
for name in pattern.findall(uk_text):
    print(name)