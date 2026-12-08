#29
import requests

def get_image_url(filename, lang="ja"):
    endpoint = f"https://{lang}.wikipedia.org/w/api.php"
    params = {
        "action": "query",
        "titles": f"File:{filename}",
        "prop": "imageinfo",
        "iiprop": "url",
        "format": "json",
    }
    headers = {"User-Agent": "nlp100-study/1.0 (your-email@example.com)"}

    response = requests.get(endpoint, params=params, headers=headers, timeout=10)
    response.raise_for_status()
    data = response.json()

    pages = data["query"]["pages"]
    page = next(iter(pages.values()))
    return page["imageinfo"][0]["url"]


flag_file = info["国旗画像"]        # 'Flag of the United Kingdom.svg'
print(get_image_url(flag_file))