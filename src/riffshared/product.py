from datetime import datetime

   

class Product:
    def __init__(self, data):
        self.__data = data
        self.title = data["title"]
        self.type = data["type"]
        self.id = data["nid"]

        self.content_rating = ""
        if "tv_rating" in data:
            self.content_rating = data["tv_rating"]

        self.description = None
        if "field_description" in data:
            self.description = data["field_description"]
        elif "short_description" in data:
            self.description = data["short_description"]
        elif "body" in data:
            self.description = data["body"]

        self.genres = []
        if "source" in data:
            if "genre" in data["source"]:
                self.genres = [x["name"] for x in data["source"]["genre"]]

        self.release_date = None
        if "released" in data:
            self.release_date = datetime.fromisoformat(data["released"])

        self.riffers = []
        if "riffers" in data:
            for riffer in data["riffers"]:
                self.riffers.append(riffer["title"])

        self.user_rating = None
        if "average_rating" in data:
            num_rating = float(data["average_rating"])
            self.user_rating = num_rating / 10




    def getPosterUrl(self) -> str|None:
        if "poster_full" in self.__data:
            return self.__data["poster_full"]["uri"]
        if "poster" in self.__data:
            return self.__data["poster"]["uri"]
        return None

    def getTitleArtUrl(self) -> str|None:
        if "title_art" in self.__data:
            return self.__data["title_art"]["uri"]
        return None

    def getPreviewUrl(self) -> str|None:
        if "preview_image" in self.__data:
            return self.__data["preview_image"]["uri"]
        return None
