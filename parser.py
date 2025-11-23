import requests
from bs4 import BeautifulSoup
import re
from time import sleep

def correct_link(link):
    for index, char in enumerate(link):
        if char not in '/.': return link[index:]
def download_image(url: str, title: str):
    sleep(1)
    resp = requests.get(url, stream=True)
    title = re.sub(r'[<>:"/\\|?*]', '', title)
    path = 'images\\' + title + '.png'
    with open(path, 'wb') as f:
        for value in resp.iter_content(1024**2):
            f.write(value)


def find_links():
    url = 'http://books.toscrape.com/catalogue/category/books/science_22/index.html'
    response = requests.get(url)
    print(response.status_code)
    soup = BeautifulSoup(response.text, 'lxml')

    cards = soup.find_all('article', class_='product_pod')
    for index, card in enumerate(cards):
        card_page_url = 'http://books.toscrape.com/catalogue/' + correct_link(card.find('a').get('href'))
        print(index + 1, card_page_url)
        yield card_page_url

def all_find_data():
    for index, link in enumerate(find_links()):
        sleep(1)
        response = requests.get(link)
        print(f'{index+1}. Status code: {response.status_code}')
        soup = BeautifulSoup(response.text, 'lxml')

        product_info = soup.find_all('tr')
        img_url = 'http://books.toscrape.com/' + correct_link(soup.find('img').get('src'))
        title = soup.find('h1').text
        description = soup.select_one('.product_page > p:nth-child(3)').text
        description = ' '.join(description.split()[:25]) + '...'
        cost = soup.find('p', class_='price_color').text[1:]
        tax = product_info[4].find('td').text[1:]
        reviews = product_info[6].find('td').text
        availability = product_info[5].find('td').text
        print(f'Title: {title}\nDescription: {description}\nImage url: {img_url}\nCost: {cost}\nTax: {tax}\nAvailability: {availability}\nReviews: {reviews}\n\n')
        download_image(img_url, title.strip().replace(' ', ''))
        yield [title, description, link, img_url, cost, tax, availability, reviews]