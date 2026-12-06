#Tody Grae Amador - Individual Movie Class

class Movie:
    def __init__(self, title, genre, director, release_year, duration):
        self.title = title
        self.genre = genre
        self.director = director
        self.release_year = realease_year
        self.duration = duration 

    def __str__(self):
        return f"{self.title} ({self.release_year}) - Directed by: {self.director}"

    
