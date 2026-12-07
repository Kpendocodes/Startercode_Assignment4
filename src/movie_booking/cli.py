"""Command-line entry point for the Movie Ticket Booking System."""
import argparse
import sys

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="movie-booking",
        description="Book movie tickets using the Movie Ticket Booking System.",
    )
    parser.add_argument("--title", default="The Batman", help="movie title")
    parser.add_argument("--seats", type=int, default=20, help="available seats")
    parser.add_argument("--name", default="John", help="customer name")
    parser.add_argument("--age", type=int, default=25, help="customer age")
    parser.add_argument("--tickets", type=int, default=2, help="tickets to book")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)

    movie = Movie(args.title, args.seats)
    customer = Customer(args.name, args.age)
    result = BookingSystem().book_ticket(customer, movie, args.tickets)

    print(f"Movie: {movie.title}")
    print(f"Customer: {customer.name} (age {customer.age})")
    print(f"Result: {result['message']}")
    print(f"Seats remaining: {movie.available_seats}")
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())