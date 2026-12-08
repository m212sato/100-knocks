#28
import json
import re

def load_uk_article(path="jawiki-country.json"):
    with open(path, encoding="utf-8") as f:
        for line in f:
            article = json.loads(line)
            if article["title"] == "イギリス":
                return article["text"]
    raise ValueError("イギリスの記事が見つかりません")

def remove_markup(value):
    # 強調(問題26)
    value = re.sub(r"'{2,5}", "", value)
    # 脚注: 自己終了タグ → 通常のタグの順に除去
    value = re.sub(r"<ref[^>]*?/>", "", value)
    value = re.sub(r"<ref[^>]*?>.*?</ref>", "", value, flags=re.DOTALL)
    # 改行タグ
    value = re.sub(r"<br\s*/?>", "\n", value)
    # テンプレート(内部リンクより先に処理する)
    value = re.sub(r"\{\{lang\|[^|}]*\|([^}]*)\}\}", r"\1", value)
    value = re.sub(r"\{\{仮リンク\|([^|}]*)\|[^}]*\}\}", r"\1", value)
    value = re.sub(r"\{\{center\|([^}]*)\}\}", r"\1", value)
    value = value.replace("{{0}}", " ")
    value = re.sub(r"\{\{en icon\}\}", "", value)
    # 内部リンク(問題27)
    value = re.sub(r"\[\[(?:[^|\]]*\|)*?([^|\]]*)\]\]", r"\1", value)
    # 外部リンク
    value = re.sub(r"\[https?://\S+\s+([^\]]*)\]", r"\1", value)
    # 残ったHTMLタグ
    value = re.sub(r"<[^>]+>", "", value)
    return value.strip()


uk_text = load_uk_article()

template = re.search(
    r"^\{\{基礎情報.*?^\}\}$", uk_text, re.MULTILINE | re.DOTALL
).group()
field_pattern = re.compile(
    r"^\|(.+?)\s*=\s*(.+?)(?=\n\||\n\}\}$)", re.MULTILINE | re.DOTALL
)

info = {key: remove_markup(value) for key, value in field_pattern.findall(template)}

for key, value in info.items():
    print(key, "=>", value)