
# Charles Mabi Sicat - Main

from Amador import Movie
from Carbungco import Watchlist

watchlist = Watchlist()

while True:
    print("\n========== AMASINGCO CINEMA ==========")
    print("[1] Add a Movie")
    print("[2] Search a Movie")
    print("[3] View Movies")
    print("[4] Remove a Movie")
    print("[5] Count Movies")
    print("[6] Exit")

    userinput = input("\nEnter your choice: ")

    if userinput == "1":
        print("\n--- ADD A MOVIE ---")

        title = input("Movie Title: ")
        genre = input("Genre: ")
        director = input("Director: ")

        try:
            release_year = int(input("Release Year: "))
            duration = int(input("Duration (minutes): "))

            movie = Movie(
                title,
                genre,
                director,
                release_year,
                duration
            )

            watchlist.add(movie)
            print("\nMovie successfully added to AMASINGCO CINEMA!")

        except ValueError:
            print("\nInvalid input. Please enter valid numbers.")

    elif userinput == "2":
        title = input("\nEnter movie title: ")
        movie = watchlist.getBy(title)

        if movie is not None:
            print("\n--- MOVIE FOUND ---")
            print(movie)
            print("Director:", movie.director)
            print("Genre:", movie.genre)
            print("Release Year:", movie.release_year)
            print("Duration:", movie.duration, "minutes")

        else:
            print("\nMovie cannot be found.")

    elif userinput == "3":
        print("\n--- YOUR MOVIE COLLECTION ---")

        movies = watchlist.getAll()

        if watchlist.count() == 0:
            print("Your AMASINGCO CINEMA is empty.")
        else:
            for number, movie in enumerate(movies, start=1):
                print(f"{number}. {movie}")

    elif userinput == "4":
        title = input("\nEnter movie to remove: ")

        if watchlist.removeBy(title):
            print("\nMovie is removed.")
        else:
            print("\nMovie not found.")

    elif userinput == "5":
        print("\nTotal movies:", watchlist.count())

    elif userinput == "6":
        print("\nThank you for using AMASINGCO CINEMA!")
        break

    else:
        print("\nInvalid choice. Please try again.")
