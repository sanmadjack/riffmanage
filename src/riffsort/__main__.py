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
            base_name = item.name[: -len("".join(item.suffixes))]
            if item.suffixes[-1] in video_extensions:
                print(f"Checking video {base_name}")
                results = search_for_product(products=products, query=base_name)
                for index, result in enumerate(results):
                    print(f"{index+1}: {result.title}")
                response = input("Please select the matching item, or S to skip: ")
                if response.lower() == "s":
                    continue
                selection_index = int(response) - 1
                selection = results[selection_index]

                organize_file(product=selection, file=item)


def search_for_product(
    products: dict[int, Product], query: str, limit: int = 5
) -> list[Product]:
    ratios: dict[int, int] = {}
    for id, data in products.items():
        ratio = fuzz.ratio(query, data.title)
        ratios[id] = ratio

    output = sorted(ratios, key=ratios.get, reverse=True)[:limit]
    return [products[x] for x in output]


if __name__ == "__main__":
    main()
