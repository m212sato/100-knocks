#25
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

template_pattern = re.compile(r"^\{\{基礎情報.*?^\}\}$", re.MULTILINE | re.DOTALL)
template = template_pattern.search(uk_text).group()

field_pattern = re.compile(
    r"^\|(.+?)\s*=\s*(.+?)(?=\n\||\n\}\}$)", re.MULTILINE | re.DOTALL
)
info = dict(field_pattern.findall(template))

for key, value in info.items():
    print(key, "=>", value)