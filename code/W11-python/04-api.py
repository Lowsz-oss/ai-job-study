import requests
url="https://api.github.com"
resp=requests.get(url)
print(f"状态码:{resp.status_code}")
data=resp.json()
print(f"列表的键有:{list(data.keys())[:5]}")