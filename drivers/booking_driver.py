"""Application Driver Layer.

The starter methods (create_movie, create_customer, book_tickets) are kept as
the low-level implementation. The given_/when_/then_ methods on top express
business intent, so acceptance tests never touch Movie, Customer or
BookingSystem directly. If the domain classes change, only this file changes.
"""
from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


class BookingDriver:
    # ---------- Starter (implementation-level) methods ----------
    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    def create_movie(self, title, seats):
        self.movie = Movie(title, seats)

    def create_customer(self, name, age):
        self.customer = Customer(name, age)

    def book_tickets(self, count):
        self.result = self.system.book_ticket(self.customer, self.movie, count)
        return self.result

    def available_seats(self):
        return self.movie.available_seats

    # ---------- Given ----------
    def given_movie_with_seats(self, seats):
        self.create_movie("The Batman", seats)

    def given_customer_aged(self, age):
        self.create_customer("Test Customer", age)

    def given_movie_is_sold_out(self):
        """Another customer buys every remaining seat."""
        buyer = self.customer
        self.create_customer("Earlier Buyer", 30)
        result = self.book_tickets(self.available_seats())
        assert result["success"], "setup failed: could not sell out the movie"
        self.customer = buyer

    # ---------- When ----------
    def when_customer_books(self, quantity):
        self.book_tickets(quantity)

    # ---------- Then ----------
    def then_booking_succeeds(self):
        assert self.result["success"], f"expected success, got {self.result}"

    def then_booking_is_rejected(self):
        assert not self.result["success"], f"expected rejection, got {self.result}"

    def then_seats_remaining(self, expected):
        actual = self.available_seats()
        assert actual == expected, f"expected {expected} seats, found {actual}"