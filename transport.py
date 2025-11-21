import urllib.request, urllib.parse, urllib.error
from urllib.request import urlopen

from bs4 import BeautifulSoup
for i in range (10):
    url = "https://somon.tj/transport/legkovyie-avtomobili/?page{i}"



def extract_info(soup):
    res=[]
    bs4_titles = soup.find_all("a", "advert__content-title")

    for title in bs4_titles:
        data = title.text.strip().split(", ")
        res.append(
        {
            "mark": data[0],
            "year": data[1],
            "price": data[2] if len(data) == 3 else None
        }
        )
    return res

url = "https://somon.tj/transport/legkovyie-avtomobili/"
html_content = urlopen(url)
soup = BeautifulSoup(html_content)

res = extract_info(soup)
print(res)

for car in res:
    print(f"mark: {car}")
