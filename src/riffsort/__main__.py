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
    subtitle_extensions = [".vtt"]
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
                selection = select_product(
                    products=products, file_name=item.name, search_term=base_name
                )
                if selection is None:
                    continue
                organize_file(product=selection, file=item)

            if item.suffixes[-1] in subtitle_extensions:
                print(f"Checking subtitles {base_name}")
                selection = select_product(
                    products=products, file_name=item.name, search_term=base_name
                )
                if selection is None:
                    continue

                organize_file(
                    product=selection, file=item, create_supporting_files=False
                )


def select_product(
    products: dict[str, Product], file_name: str, search_term: str
) -> Product | None:
    results = search_for_product(products=products, query=search_term)
    custom_search = None
    while True:
        response = ""
        print(f"For file {RED}{file_name}{RESET}, searching for:")
        print(f"    {YELLOW}{custom_search or search_term}{RESET}")
        print("Results:")
        if not any(results):
            response = input(
                f"{RED}No matches found{RESET}, {GREEN}S{RESET} to Skip, {GREEN}C{RESET} for custom search:"
            )
        else:
            last_color = GREEN
            for index, result in enumerate(results):
                last_color = COLOR_GRADES[index]
                print(
                    f"   {last_color}{index+1}{RESET}: {result.title} ({result.release_year}) ({result.id})"
                )
            response = input(
                f"Enter number of matching title [{BLUE}1{RESET}-{last_color}{len(results)}{RESET}], {GREEN}S{RESET} to Skip, {GREEN}C{RESET} for custom search:"
            )
        if response.lower() == "s":
            return None
        if response.lower() == "c":
            response = input(f"Enter custom search for {search_term}:")
            if response.strip() != "":
                custom_search = response
                results = search_for_product(products=products, query=custom_search)

        try:
            selection_index = int(response) - 1
            if selection_index < 0 or selection_index > len(results):
                print(f"{RED}Invalid selection{RESET}")
            else:
                return results[selection_index]
        except ValueError:
            _ = 1
            # LOOOOP AROUND


def search_for_product(
    products: dict[str, Product], query: str, limit: int = 5
) -> list[Product]:
    ratios: dict[str, int] = {}
    for id, data in products.items():
        ratio = fuzz.ratio(query, data.title)
        ratios[id] = ratio

    output = sorted(ratios, key=ratios.get, reverse=True)[:limit]
    return [products[x] for x in output]


if __name__ == "__main__":
    main()
