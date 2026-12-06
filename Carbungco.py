
# Mary Louize P. Carbungco - Container Class
from Amador import Movie
class Watchlist:
    def __init__(self):
        self.movies = []

    def add(self, movie):
        if isinstance(movie, Movie):
            self.movies.append(movie)
            return True
        return False

    def getBy(self, info):
        for movie in self.movies:
            if movie.title.strip().casefold() == info.strip().casefold():
                return movie
        return None

    def getAll(self):
        return self.movies

    def removeBy(self, info):
        movie = self.getBy(info)

        if movie is not None:
            self.movies.remove(movie)
            return True
        return False

    def count(self):
        return len(self.movies)
