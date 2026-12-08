#27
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

template = re.search(r"^\{\{基礎情報.*?^\}\}$", uk_text, re.MULTILINE | re.DOTALL).group()
field_pattern = re.compile(
    r"^\|(.+?)\s*=\s*(.+?)(?=\n\||\n\}\}$)", re.MULTILINE | re.DOTALL
)

emphasis_pattern = re.compile(r"'{2,5}")
link_pattern = re.compile(r"\[\[(?:[^|\]]*\|)*?([^|\]]*)\]\]")

info = {}
for key, value in field_pattern.findall(template):
    value = emphasis_pattern.sub("", value)        # 問題26
    value = link_pattern.sub(r"\1", value)         # 問題27
    info[key] = value

for key, value in info.items():
    print(key, "=>", value)