import requests
print(requests.get(f"https://cn-jz3k.onrender.com/experiment/{int(input('Exp no:3 '))}?view=true").text)