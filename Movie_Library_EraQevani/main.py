from Classes.movie import Movie
from Classes.library import Library
mylibrary=Library()

mylibrary.downloadmovies("textfiles/movies.txt")   #a method that downloads movies from file:movie.txt in my library
choice=""

while choice !="exit":
    print("\n My Library Menu\n")
    print("add-Add a movie in my library")
    print("display-Show all my movies")
    print("search-Search for a specific movie")
    print("rate-Give a rating score to a movie")
    print("delete-Delete a movie")
    print("save-Save movies")
    print("exit-Exit the library")

    choice=input("Enter your choice:")

    if choice=="add":          #a method that adds movies in my library
        title = input("Title:")
        genre = input("Genre:")
        director = input("Director:")
        year = int(input("Year:"))
        movie = Movie(title, genre, director, year)
        mylibrary.addmovie(movie)

    elif choice == "display":   #a method that displays movies in my library
        mylibrary.displaymovie()
    elif choice == "search":     #a method that searches a movie
        attribute = input("Search by (title/genre/director/year): ")
        value = input("Value: ")
        mylibrary.searchmovie(attribute, value)
    elif choice == "rate":       #a method that rates a movie
        title = input("Movie title: ")
        rating = input("Rating (0-10): ")
        if rating=="None":
            rating=None
        else:
            rating =float(input("Rating (0-10): "))
        mylibrary.ratemovie("title", title, rating)
    elif choice == "delete":     #a method that deletes a movie
        title = input("Movie title to delete: ")
        mylibrary.deletemovie("title", title)
    elif choice == "save":       #a method that saves the changes in a text file
        mylibrary.savemovies("textfiles/mylibrary.txt")
    elif choice=="exit":
        print("End!")
    else:
        print("Invalid choice!!Please try again!")





