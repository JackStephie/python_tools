import requests
from bs4 import BeautifulSoup
r = requests.get("https://books.toscrape.com/")
print(r.status_code)
print(r.text[:200])
soup = BeautifulSoup(r.text,"html.parser")
for a in soup.find_all("a"):
    print(a.get('href'))


