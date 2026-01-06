from bs4 import BeautifulSoup

def parse_data(html_content):
    try:
        soup = BeautifulSoup(html_content, 'html.parser')
        cards = soup.find_all("article", class_="product_pod")
        data = []
        for card in cards:
            temp_book = {}
            title = card.h3.a["title"]
            price = card.find("p", class_="price_color").text
            temp_book["title"] = title
            temp_book["price"] = price
            data.append(temp_book)
        return data
    except Exception as e:
        print(f"Error: {e}")






