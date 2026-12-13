import asyncio
import os
import sys
import logging
import requests
from riffshared import *

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():
    logging.info("Downloading list of riffs")
    releases_url = "https://www.rifftrax.com/api/dante/product_sort/release_date"
    product_url_root = "https://www.rifftrax.com/api/dante/product_display/"

    response = requests.get(releases_url)
    response.raise_for_status()

    write_product_ids_file(response.json()["sorted"])

    product_ids = get_product_ids()

    for product_id in product_ids:
        if check_for_product_file(id=product_id):
            logging.info(f"Already have data for product {product_id}")
        else:
            logging.info(f"Downloading data for riff {product_id}")

            product_url = f"{product_url_root}{product_id}"
            response = requests.get(product_url)
            response.raise_for_status()
            data = response.json()
            logging.info(f"Found {data["type"]} named {data["title"]}, saving")
            write_product_file(id=product_id, content=response.text)

        product_datas = get_product_data(id=product_id)

        for product_data in product_datas:
            for riffer in product_data.riffers:
                if not check_for_riffer_image(name=riffer):
                    uri = product_data.getActorImageUrl(name=riffer)
                    if uri is None:
                        logging.info(f"No image for riffer {riffer}")
                    else:
                        logging.info(f"Downloading image for riffer {riffer}")
                        response = requests.get(uri)
                        response.raise_for_status()
                        write_riffer_image(name=riffer, data=response.content)

            if not check_for_product_poster(id=product_data.nid):
                poster_url = product_data.getPosterUrl()
                if poster_url is None:
                    logging.info(
                        f"No poster for {product_data.type} {product_data.title} ({product_data.id})"
                    )
                else:
                    logging.info(
                        f"Downloading poster for {product_data.type} {product_data.title} ({product_data.id})"
                    )
                    response = requests.get(poster_url)
                    response.raise_for_status()
                    write_product_poster(id=product_data.nid, data=response.content)

            if not check_for_product_title_art(id=product_data.nid):
                title_art_url = product_data.getTitleArtUrl()
                if title_art_url is None:
                    logging.info(
                        f"No title art for {product_data.type} {product_data.title} ({product_data.id})"
                    )
                else:
                    logging.info(
                        f"Downloading title art for {product_data.type} {product_data.title} ({product_data.id})"
                    )
                    response = requests.get(title_art_url)
                    response.raise_for_status()
                    write_product_title_art(id=product_data.nid, data=response.content)

            if not check_for_product_preview(id=product_data.nid):
                preview_url = product_data.getPreviewUrl()
                if preview_url is None:
                    logging.info(
                        f"No title art for {product_data.type} {product_data.title} ({product_data.id})"
                    )
                else:
                    logging.info(
                        f"Downloading preview for {product_data.type} {product_data.title} ({product_data.id})"
                    )
                    response = requests.get(preview_url)
                    response.raise_for_status()
                    write_product_preview(id=product_data.nid, data=response.content)


if __name__ == "__main__":
    main()
