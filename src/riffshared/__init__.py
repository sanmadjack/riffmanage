import xml.etree.ElementTree as ET
from pathlib import Path
import logging
import json
from .product import Product
from pathvalidate import sanitize_filename

RED = "\033[31m"
ORANGE = "\033[38;5;208m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
BLUE = "\033[34m"
BOLD = "\033[1m"
RESET = "\033[0m"


COLOR_GRADES = [BLUE, GREEN, YELLOW, ORANGE, RED]


def prepare_data_path() -> Path:
    user_data_dir = Path.home() / ".riffmanage"
    user_data_dir.mkdir(parents=True, exist_ok=True)
    logging.debug(f"User data folder created at: {user_data_dir}")
    return user_data_dir


def get_product_ids_file_path() -> Path:
    data_path = prepare_data_path()
    file_path = data_path / "products.json"
    return file_path.resolve()


def write_product_ids_file(ids: list[int]) -> Path:
    file_path = get_product_ids_file_path()
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(ids, file, indent=4)

    return file_path


def get_product_ids() -> list[int]:
    file_path = get_product_ids_file_path()
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
        return data


def get_product_files_path() -> Path:
    data_path = prepare_data_path() / "products"
    data_path.mkdir(parents=True, exist_ok=True)
    return data_path.resolve()


def get_product_file_path(id: int) -> Path:
    data_path = get_product_files_path()
    file_path = data_path / f"{id}.json"
    return file_path.resolve()


def check_for_product_file(id: int) -> bool:
    file_path = get_product_file_path(id=id)
    return file_path.exists()


def write_product_file(id: int, content) -> Path:
    file_path = get_product_file_path(id=id)
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

    return file_path


# These IDs represent multiple videos. Fun.
class SplitSpec:
    def __init__(self, title_split: str, description_split: str) -> None:
        self.title_split = title_split
        self.description_split = description_split


SPLIT_IDS: dict[int, SplitSpec] = {
    4007241: SplitSpec(title_split="+", description_split="<h3>")
}


def load_product_json(path: Path) -> list[Product]:
    with open(path, "r", encoding="utf-8") as file:
        data = json.load(file)
        product_data = Product(data)
        id = product_data.nid

        if id in SPLIT_IDS:
            data1 = Product(data)
            data2 = Product(data)
            data1.id = f"{product_data.id}-1"
            data2.id = f"{product_data.id}-2"
            splits = product_data.title.split(SPLIT_IDS[id].title_split)
            data1.title = splits[0].strip()
            data2.title = splits[1].strip()

            if product_data.description is not None:
                description_split_index = product_data.description.index(
                    SPLIT_IDS[id].description_split, 1
                )
                data1.description = product_data.description[:description_split_index]
                data2.description = product_data.description[description_split_index:]
            return [data1, data2]
        else:
            return [Product(data)]


def get_product_data(id: int) -> list[Product]:
    file_path = get_product_file_path(id=id)
    return load_product_json(path=file_path)


def get_all_product_data() -> dict[str, Product]:
    path = get_product_files_path()
    output: dict[str, Product] = {}
    for item in path.iterdir():
        if item.is_file() and item.suffix == ".json":
            datas = load_product_json(path=item)
            for data in datas:
                output[data.id] = data
    return output


def get_product_poster_path(id: int) -> Path:
    data_path = prepare_data_path() / "posters"
    data_path.mkdir(parents=True, exist_ok=True)
    file_path = data_path / f"{id}.jpg"
    return file_path.resolve()


def check_for_product_poster(id: int) -> bool:
    file_path = get_product_poster_path(id=id)
    return file_path.exists()


def write_product_poster(id: int, data) -> Path:
    file_path = get_product_poster_path(id=id)
    with open(file_path, "wb") as file:
        file.write(data)

    return file_path


def get_product_title_art_path(id: int) -> Path:
    data_path = prepare_data_path() / "title_art"
    data_path.mkdir(parents=True, exist_ok=True)
    file_path = data_path / f"{id}.png"
    return file_path.resolve()


def check_for_product_title_art(id: int) -> bool:
    file_path = get_product_title_art_path(id=id)
    return file_path.exists()


def write_product_title_art(id: int, data) -> Path:
    file_path = get_product_title_art_path(id=id)
    with open(file_path, "wb") as file:
        file.write(data)

    return file_path


def get_product_preview_path(id: int) -> Path:
    data_path = prepare_data_path() / "preview"
    data_path.mkdir(parents=True, exist_ok=True)
    file_path = data_path / f"{id}.jpg"
    return file_path.resolve()


def check_for_product_preview(id: int) -> bool:
    file_path = get_product_preview_path(id=id)
    return file_path.exists()


def write_product_preview(id: int, data) -> Path:
    file_path = get_product_preview_path(id=id)
    with open(file_path, "wb") as file:
        file.write(data)

    return file_path


def get_riffer_image_path(name: str) -> Path:
    data_path = prepare_data_path() / "riffers"
    data_path.mkdir(parents=True, exist_ok=True)
    file_path = data_path / f"{name.replace(" ","_")}.jpg"
    return file_path.resolve()


def check_for_riffer_image(name: str) -> bool:
    file_path = get_riffer_image_path(name=name)
    return file_path.exists()


def write_riffer_image(name: str, data) -> Path:
    file_path = get_riffer_image_path(name=name)
    with open(file_path, "wb") as file:
        file.write(data)

    return file_path


def get_product_subtitles_path(id: int) -> Path:
    data_path = prepare_data_path() / "subtitles"
    data_path.mkdir(parents=True, exist_ok=True)
    file_path = data_path / f"{id}.vtt"
    return file_path.resolve()


def check_for_product_subtitles(id: int) -> bool:
    file_path = get_product_subtitles_path(id=id)
    return file_path.exists()


def generate_nfo_file(product: Product, path: str | Path):
    movie = ET.Element("movie")

    title = ET.SubElement(movie, "title")
    title.text = product.title

    year = ET.SubElement(movie, "year")
    year.text = str(product.release_year)

    mpaa = ET.SubElement(movie, "mpaa")
    mpaa.text = product.content_rating

    userrating = ET.SubElement(movie, "userrating")
    userrating.text = str(product.user_rating)

    plot = ET.SubElement(movie, "plot")
    plot.text = product.description

    outline = ET.SubElement(movie, "outline")
    outline.text = product.description

    uniqueid = ET.SubElement(movie, "uniqueid", type="rifftrax", default="true")
    uniqueid.text = str(product.id)

    for genre_name in product.genres:
        genre = ET.SubElement(movie, "genre")
        genre.text = genre_name

    for tag_name in product.tags:
        tag = ET.SubElement(movie, "tag")
        tag.text = tag_name

    if product.release_date is not None:
        premiered = ET.SubElement(movie, "premiered")
        premiered.text = product.release_date.isoformat()

    studio = ET.SubElement(movie, "studio")
    studio.text = "Rifftrax"

    for riffer in product.riffers:
        actor = ET.SubElement(movie, "actor")

        name = ET.SubElement(actor, "name")
        name.text = riffer

        role = ET.SubElement(actor, "role")
        role.text = "Riffer"

    ET.indent(movie, space="    ")
    tree = ET.ElementTree(movie)
    with open(path, "wb") as f:
        tree.write(
            f,
            encoding="utf-8",
            xml_declaration=True,
        )


def organize_file(product: Product, file: Path, create_supporting_files: bool = True):
    if not file.is_file():
        raise Exception(f"File does not exist: {file}")
    path_name = sanitize_filename(f"{product.title} ({product.release_year})")
    extension = file.suffixes[-1]

    target_path = file.parent / path_name
    target_path.mkdir(parents=True, exist_ok=True)

    target_file_path = target_path / f"{path_name}{extension}"

    if target_file_path.exists():
        raise Exception(f"File {target_file_path} already exists")

    if create_supporting_files:
        target_nfo_path = target_path / f"movie.nfo"
        target_nfo_path.unlink(missing_ok=True)
        generate_nfo_file(product=product, path=target_nfo_path)

        poster_path = get_product_poster_path(id=product.nid)
        if poster_path.is_file():
            target_poster_path = target_path / "poster.jpg"
            if not target_poster_path.exists():
                poster_path.copy(target_poster_path)

        logo_path = get_product_title_art_path(id=product.nid)
        if logo_path.is_file():
            target_logo_path = target_path / "logo.png"
            if not target_logo_path.exists():
                logo_path.copy(target_logo_path)

        for riffer in product.riffers:
            if check_for_riffer_image(name=riffer):
                source_image = get_riffer_image_path(name=riffer)
                target_riffer_image = target_path / ".actors" / source_image.name
                if not target_riffer_image.exists():
                    target_riffer_image.parent.mkdir(parents=True, exist_ok=True)
                    source_image.copy(target_riffer_image)

    file.move(target_file_path)
    print(
        f"Moved {YELLOW}{file.name}{RESET} to {GREEN}{path_name}/{target_file_path.name}{RESET}"
    )
