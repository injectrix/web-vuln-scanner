import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def extract_forms(url):
    forms = []
    try:
        res = requests.get(url, timeout=5)
        soup = BeautifulSoup(res.text, "html.parser")

        for form in soup.find_all("form"):
            action = form.get("action")
            method = form.get("method", "get").lower()
            inputs = [inp.get("name") for inp in form.find_all("input") if inp.get("name")]
            forms.append({"action": urljoin(url, action), "method": method, "inputs": inputs})
    except:
        pass
    return forms
