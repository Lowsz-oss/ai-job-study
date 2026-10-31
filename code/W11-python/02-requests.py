import requests
x=requests.get("https://api.github.com")
print("状态码:",x.status_code)
print("前一百个字符:",x.text[:100])