import requests
from bs4 import BeautifulSoup

def run(target):
    if not target.startswith("http"):
        target = f"http://{target}"

    try:
        response = requests.get(target, timeout=5)
        soup = BeautifulSoup(response.text, 'html.parser')
        links = []

        for link in soup.find_all('a', href=True):
            links.append(link['href'])

        return "\n".join(links[:10]) # سنعرض أول 10 روابط فقط للترتيب
    except Exception as e:
        return f"Error crawling: {e}"
