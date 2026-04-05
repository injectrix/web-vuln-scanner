import requests

def test_xss(form):
    url = form["action"]
    method = form["method"]
    inputs = form["inputs"]
    payload = "<script>alert(1337)</script>"
    data = {inp: payload for inp in inputs}

    try:
        res = requests.post(url, data=data, timeout=5) if method == "post" else requests.get(url, params=data, timeout=5)
        return payload in res.text
    except:
        return False
