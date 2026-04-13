class Movie:
    """Movies with details such as title, genre, director, release year and rating"""
    def __init__(self, title, genre, director, year, rating=None):
        """Creates a new Movie objects with 5 Attributes
        Attributes: title= Title of the movie in string
                    genre=genre of the movie in string
                    director= From whom was the movie directed in string
                    year=When was the movie released in int
                    rating=The score that we give to the movie after having seen it in float.
                           Default is None because rating is optional"""
        self.title = title
        self.genre = genre
        self.director = director
        self.year = year
        self.setrating(rating)


    def setrating(self,rating):
        """Sets the movie rating
        :Attributes: rating=The score that we give to the movie after having seen it in float. Between 0.0 and 10.0"""
        if rating==None:
            self.rating=None
            return
        try:
            rating=float(rating)
        except ValueError:
            #print("Invalid rating! Must be a float number!!")
            self.rating=None
            return
        if 0<=rating<=10:
               self.rating=rating

        else:

              self.rating=None

    def __str__(self):
        """Gives back all movie information including rating if not None
        returns:a string"""
        if self.rating is not None:
           return (f"{self.title} is a {self.genre} film, directed by {self.director}.It came out in {self.year}.I rate it {self.rating} out of 10")
        else:
            return (f"{self.title} is a {self.genre} film, directed by {self.director}.It came out in {self.year}")
#movie1=Movie("Lord of the Rings","Fantasy","Peter Jackson",2001,20)
#print(movie1)