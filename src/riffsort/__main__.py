import logging
from pathlib import Path
from fuzzywuzzy import fuzz
from fuzzywuzzy import process
from riffshared import *

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    video_extensions = [".divx", ".mp4"]
    cwd = Path.cwd()
    print(f"Operating on path {cwd}")

    print("Loading known rifftrax products...")
    products = get_all_product_data()
    print(f"{len(products)} products loaded")
    
    for item in cwd.iterdir():
        if item.is_file():
            file_name = item.name 
            base_name = item.name[:-len("".join(item.suffixes))]
            if item.suffixes[-1] in video_extensions:
                print(f"Checking video {base_name}")
                results = search_for_product(products=products, query=base_name)
                i = 1
                for result in results:
                    print(f"{1}: {result.title}")
                    i += 1
                name = input("Please select the matching item: ")


def search_for_product(products: dict[int,Product], query:str, limit:int = 10) -> list[Product]:
    ratios: dict[int, int]  = {}
    for id, data in products.items():
        ratio = fuzz.ratio(query, data.title)
        ratios[id] = ratio

    output = sorted(ratios, key=ratios.get, reverse=True)[:10]
    return []

    
    


if __name__ == "__main__":
    main()
