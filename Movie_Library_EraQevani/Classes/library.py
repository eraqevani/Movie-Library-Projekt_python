from .movie import Movie
class Library:
    """A class where we create a movie library. It stores movies and allows the user to manage them through
    different defined methods."""
    def __init__(self):
        """Creates a movie library where later we can add, display, rate, delete, etc them
         returns:an empty list where we will store our movies"""
        self.movies =[]

    def addmovie(self, movie: Movie):  # instead of writing once again the attributes,
                                        # we can give all the attributes already created in class Movie
                                        # directly by defining movie as a Movie type
        """Adds a movie to the library
        Attributes: movie is a Movie(Object from Movie class) type """
        self.movies.append(movie)
        print(f"{movie.title} has been added in your library")

    def displaymovie(self):
        """Displays the movies that are in the library. If there are not any movies in the library returns an empty library"""
        if len(self.movies) == 0:
            print("No movies can be found in your library")
            return self.movies
        for i in range(len(self.movies)):
            movie = self.movies[i]
            print(f"{i + 1}:{movie}")

    def searchmovie(self, attribute, value):
        """Searches movies by a specific attribute. It can be any of the attributes that class Movie has.
        Parameter:attribute= attributes that are assigned to the movie in string
                  value=values that each attribute has
        returns a list with movies that match the search"""
        found = []
        for movie in self.movies:
            if attribute == "title" and value == movie.title:
                found.append(movie)
            elif attribute == "genre" and value == movie.genre:
                found.append(movie)
            elif attribute == "director" and value == movie.director:
                found.append(movie)
            elif attribute == "year" and value == movie.year:
                found.append(movie)
            elif attribute == "rating" and value == movie.rating:
                found.append(movie)
        if found:
            print(f"We have found {len(found)} movies: ")
            for movies in found:
                print(movies)
        else:
            print("No movies found in your search!!")
        return found

    def ratemovie(self, attribute, value, rating):
        """Rates a movie
        parameter:attributes that are assigned in string
                  value that an attribute has
                  rating in float"""
        movies = self.searchmovie(attribute,value)
        for movie in movies:
            movie.setrating(rating)
            if movie.rating != None:
                print(f"{movie.title} has a rating of {movie.rating} out of 10")
            elif movie.rating== None:
                print(f" You didn't rate {movie.title}")
            else:
                print(f"{movie.title} could not be rated!!Invalid rating!!")


    def deletemovie(self, attribute, value):
        """Deletes a movie from the library
        parameter:attributes that are assigned in string
                  value that an attribute has"""
        movies = self.searchmovie(attribute, value)
        for movie in movies:
            self.movies.remove(movie)
            print(f"{movie.title} was deleted from your library")


    def downloadmovies(self,filename):
        """Downloads movies in my library from a text file.
        First will check if the file exists or no
        parameter: filename- the file where the movie information are"""
        try:
            file=open(filename, "r", encoding="UTF-8")
            for line in file:
                parts=line.split(", ")
                if len(parts)!=4:
                     continue
                (title, genre, director, year)=parts
                movie=Movie(title,genre,director,int(year))
                self.addmovie(movie)
            file.close()
            print(f"{len(self.movies)} are added in my library")
        except FileNotFoundError:
            print("No file found!!")
    def savemovies(self,filename):
        """Saves the movies in a text file
        parameter: filename-the file were we will save the movies"""
        try:
            file=open(filename,"w",encoding="UTF-8")
            for movie in self.movies:
                if movie.rating !=None:
                    line=f"{movie.title}, {movie.genre}, {movie.director}, {movie.year}, {movie.rating}\n"
                else:
                    line=f"{movie.title}, {movie.genre}, {movie.director}, {movie.year}\n"
                file.write(line)
            file.close()
            print(f"{len(self.movies)} movies are saved in {filename}")
        except FileNotFoundError:
            print("No file found!")




