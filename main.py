
import requests
from bs4 import BeautifulSoup

url = "https://cars.pl.ua/catalog/filters/marka_ferrari"

site = requests.get(url)
soup = BeautifulSoup(site.text, "html.parser")

price = 78018934

cars = soup.find_all("a")

for car in cars:
    if "Ferrari" in car.text and "$" in car.text:
        print("знайдено Ferrari:", car.text)
        break

salary = int(input("вкажіть свою місячну зп ($): "))

expenses = salary * 0.3
saving = salary - expenses

if saving <= 0:
    print("вашої зп не вистачає")
else:
    months = price / saving
    years = months / 12

    print("ціна автомобіля:", price, "$")
    print("ви можете відкладати:", saving, "$")
    print("потрібно місяців:", round(months))
    print("потрібно років:", round(years, 1))
