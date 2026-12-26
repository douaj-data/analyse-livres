import requests
from bs4 import BeautifulSoup
import csv

base_url = "http://books.toscrape.com/"
tous_les_livres = []

for page_num in range(1, 51):
    url = base_url + "catalogue/page-" + str(page_num) + ".html"
    response = requests.get(url)
    response.encoding = response.apparent_encoding
    page = BeautifulSoup(response.text, "html.parser")
    livres = page.find_all("article", class_="product_pod")
    for livre in livres:
        nom = livre.find("h3").find("a")["title"]
        prix = livre.find("p", class_="price_color").text
        note = livre.find("p", class_="star-rating")["class"][1]
        tous_les_livres.append([nom, prix, note])

with open("mes_1000_livres.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["الاسم", "السعر", "التقييم"])
    writer.writerows(tous_les_livres)

print("OK:", len(tous_les_livres), "livres!")
