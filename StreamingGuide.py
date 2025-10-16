# Author: Cullen Rance
# GitHub username: CRanc351
# File: StreamingGuide.py
# Date: 10-15-2025

"""
Indexes items in a streaming service, specifically movies, by director, release year, and genre.

This module defines three classes: Movie, StreamingService, and StreamingGuide,
to manage movies and services that stream them for the convenience of the user.
"""

class Movie:
    """
    Represents a movie with attributes for title, genre, director, and release year.
    All data members are marked as private with a single leading underscore.
    """
    def __init__(self, title: str, genre: str, director: str, year: int):
        """
        Initializes a new Movie object.
        """
        self._title = title
        self._genre = genre
        self._director = director
        self._year = year

    # Getter Methods
    def get_title(self) -> str:
        """Returns the title of the movie."""
        return self._title

    def get_genre(self) -> str:
        """Returns the genre of the movie."""
        return self._genre

    def get_director(self) -> str:
        """Returns the director of the movie."""
        return self._director

    def get_year(self) -> int:
        """Returns the release year of the movie."""
        return self._year

# ----------------------------------------------------------------------

class StreamingService:
    """
    Represents a streaming service with a name and a catalog of Movies.
    All data members are marked as private with a single leading underscore as noted by the prior rubric.
    """

    def __init__(self, name: str):
        """
        Begins the StreamingService with name and an empty catalog.
        """
        self._name = name
        # Catalog: {movie_title (str): Movie_object}
        self._catalog = {}

    # Getter Methods
    def get_name(self) -> str:
        """
        Returns the name of the streaming service.
        """
        return self._name

    def get_catalog(self) -> dict:
        """
        Returns the movie catalog dictionary.
        """
        return self._catalog

    def add_movie(self, movie: Movie):
        """
        Adds a Movie object to the catalog using its title as the key.
        Uses movie.get_title() to access the movie's title.
        """
        title = movie.get_title()
        self._catalog[title] = movie
        print(f"Added movie '{title}' to {self._name}'s catalog.")

    def delete_movie(self, title: str):
        """
        Removes a movie from the catalog using its title as the key.
        """
        if title in self._catalog:
            del self._catalog[title]
            print(f"Deleted movie '{title}' from {self._name}'s catalog.")
        else:
            print(f"Movie '{title}' not found in {self._name}'s catalog.")

    def __str__(self):
        """String representation of the Streaming Service object."""
        count = len(self._catalog)
        return f"StreamingService(Name: {self._name}, Movies in Catalog: {count})"

# ----------------------------------------------------------------------

class StreamingGuide:
    """
    Manages a collection of StreamingService objects.
    All data members are marked as private with a single leading underscore.
    """

    def __init__(self):
        """
        Initializes the StreamingGuide with an empty list of streaming services.
        """
        self._services = []

    # Getter Method
    def get_services(self) -> list:
        """Returns a list of StreamingService objects."""
        return self._services

    def add_streaming_service(self, service: StreamingService):
        """
        Adds a StreamingService object to the list of services.
        """
        self._services.append(service)
        print(f"Added streaming service: {service.get_name()}")

    def delete_streaming_service(self, name: str):
        """
        Removes a StreamingService from the list by its name.
        """
        initial_count = len(self._services)
        # Filters the list, using the getter method to check the service's name
        self._services = [service for service in self._services if service.get_name() != name]

        if len(self._services) < initial_count:
            print(f"Deleted streaming service: {name}")
        else:
            print(f"Streaming service '{name}' not found.")

    def who_streams_this_movie(self, movie_title: str) -> dict or None:
        """
        Searches all managed streaming services for a specific movie title after user defines movie_title.
        Accesses all data from objects using getter methods. Initializes empty list, and gives empty values to
        the variables we're trying to find. In this case, movie_year and movie_found.
        """
        streaming_services_names = []
        movie_year = None
        movie_found = False

        for service in self.get_services():
            # Call get_catalog() to access the service's catalog data (encapsulation).
            catalog = service.get_catalog()

            if movie_title in catalog:
                movie_found = True
                # Call get_name() to access the service's name, saves name of streaming service if movie found.
                streaming_services_names.append(service.get_name())

                if movie_year is None:
                    movie_object = catalog[movie_title]
                    # Call get_year() to access the Movie object's year
                    movie_year = movie_object.get_year()

        if movie_found:
            return {
                'title': movie_title,
                'year': movie_year,
                'services': streaming_services_names
            }
        else:
            return None