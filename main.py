import pandas as pd
from core.network_manager import get_page_content
from core.data_parser import parse_data


def main():
    url = "http://books.toscrape.com/"

    print("Connecting to the website...")
    html = get_page_content(url)

    if html is not None:
        print("Parsing data...")
        data = parse_data(html)

        if data:
            df = pd.DataFrame(data)
            output_path = "output/books.xlsx"
            df.to_excel(output_path, index=False)
            print(f"✅ Success! Data saved to '{output_path}'.")
        else:
            print("❌ No data found! Please check the parser logic.")
    else:
        print("❌ Connection failed! Please check the network manager.")


if __name__ == "__main__":
    main()