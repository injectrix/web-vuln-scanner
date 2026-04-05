import requests
ERROR_PATTERNS = ["sql", "syntax", "mysql", "query failed"]

def test_sqli(form):
    url = form["action"]
    method = form["method"]
    inputs = form["inputs"]
    payload = "' OR '1'='1"
    data = {inp: payload for inp in inputs}

    try:
        res = requests.post(url, data=data, timeout=5) if method == "post" else requests.get(url, params=data, timeout=5)
        return any(error in res.text.lower() for error in ERROR_PATTERNS)
    except:
        return False
