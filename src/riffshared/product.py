from datetime import datetime


class Product:
    def __init__(self, data: dict):
        self.__data: dict = data
        self.title: str = str(data["title"])  # This is to handle titles like "300"
        self.type: str = data["type"]
        self.id: str = str(data["nid"])
        self.nid: int = data["nid"]

        self.content_rating: str | None = ""
        if "tv_rating" in data:
            self.content_rating = data["tv_rating"]["rating"]

        self.description: str | None = None
        if "field_description" in data:
            self.description = data["field_description"]
        elif "short_description" in data:
            self.description = data["short_description"]
        elif "body" in data:
            self.description = data["body"]

        self.genres: list[str] = []
        if "source" in data:
            if "genre" in data["source"]:
                self.genres = [x["name"] for x in data["source"]["genre"]]

        self.release_year: int | None = None
        self.release_date: datetime | None = None
        if "released" in data:
            self.release_date = datetime.fromisoformat(data["released"])
            self.release_year = self.release_date.year

        self.riffers: list[str] = []
        if "riffers" in data:
            for riffer in data["riffers"]:
                self.riffers.append(riffer["title"])

        self.user_rating: float | None = None
        if "average_rating" in data:
            num_rating = float(data["average_rating"])
            self.user_rating = num_rating / 10

        self.tags: list[str] = []
        if "riffers" in data:
            for riffer in data["riffers"]:
                self.riffers.append(riffer["title"])

    def getPosterUrl(self) -> str | None:
        if "poster_full" in self.__data:
            return self.__data["poster_full"]["uri"]
        if "poster" in self.__data:
            return self.__data["poster"]["uri"]
        return None

    def getTitleArtUrl(self) -> str | None:
        if "title_art" in self.__data:
            return self.__data["title_art"]["uri"]
        return None

    def getPreviewUrl(self) -> str | None:
        if "preview_image" in self.__data:
            return self.__data["preview_image"]["uri"]
        return None

    def getActorImageUrl(self, name: str) -> str | None:
        output = [x for x in self.__data["riffers"] if x["title"] == name][0]
        if "photo" in output and "uri" in output["photo"]:
            return output["photo"]["uri"]
        return None
