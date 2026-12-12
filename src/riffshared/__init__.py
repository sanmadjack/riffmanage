import xml.etree.ElementTree as ET
from pathlib import Path
import logging
import json
from .product import Product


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


def get_product_data(id: int) -> Product:
    file_path = get_product_file_path(id=id)
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
        return Product(data)


def get_all_product_data() -> dict[int, Product]:
    path = get_product_files_path()
    output = {}
    for item in path.iterdir():
        if item.is_file() and item.suffix == ".json":
            with open(item, "r", encoding="utf-8") as file:
                data = Product(json.load(file))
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


def get_product_subtitles_path(id: int) -> Path:
    data_path = prepare_data_path() / "subtitles"
    data_path.mkdir(parents=True, exist_ok=True)
    file_path = data_path / f"{id}.vtt"
    return file_path.resolve()


def check_for_product_subtitles(id: int) -> bool:
    file_path = get_product_subtitles_path(id=id)
    return file_path.exists()


def generate_nfo_file(product: Product, path: str):
    movie = ET.Element("movie")

    title = ET.SubElement(movie, "title")
    title.text = product.title

    mpaa = ET.SubElement(movie, "mpaa")
    mpaa.text = product.content_rating

    userrating = ET.SubElement(movie, "userrating")
    userrating.text = str(product.user_rating)

    plot = ET.SubElement(movie, "plot")
    plot.text = product.description

    uniqueid = ET.SubElement(movie, "uniqueid", type="rifftrax", default="true")
    uniqueid.text = product.id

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
        name.text = riffer.name

        role = ET.SubElement(actor, "role")
        role.text = "Riffer"

    ET.indent(movie, space="    ")
    tree = ET.ElementTree(movie)
    tree.write(
        path,
        encoding="utf-8",
        xml_declaration=True,
    )
