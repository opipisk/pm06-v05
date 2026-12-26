# Проверка граничного запроса варианта 05
# По контракту: end=2027-03-08 -> записи 501 и 502

import json
import urllib.request

URL = "http://127.0.0.1:5186/api/records?end=2027-03-08"

def test_granica():
    with urllib.request.urlopen(URL) as otvet:
        status = otvet.status
        telo = json.loads(otvet.read().decode("utf-8"))
    ids = [z["id"] for z in telo]
    assert status == 200 and ids == [501, 502], (
        "FAIL: status " + str(status) + ", ids " + str(ids) + ", expected [501, 502]"
    )

if __name__ == "__main__":
    try:
        test_granica()
        print("PASS: end=2027-03-08 -> [501, 502]")
    except AssertionError as e:
        print(e)