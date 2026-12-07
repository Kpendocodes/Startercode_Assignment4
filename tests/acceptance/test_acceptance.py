import pytest
from drivers.booking_driver import BookingDriver


@pytest.fixture
def app():
    return BookingDriver()


# ---------- Successful scenarios ----------

def test_successful_booking(app):
    # Given a movie has 20 available seats
    app.given_movie_with_seats(20)
    # And a customer is 25 years old
    app.given_customer_aged(25)
    # When the customer books 2 tickets
    app.when_customer_books(2)
    # Then the booking is successful
    app.then_booking_succeeds()
    # And 18 seats remain available
    app.then_seats_remaining(18)


def test_booking_all_remaining_seats(app):
    # Given a movie has 5 available seats
    app.given_movie_with_seats(5)
    # And a customer is 30 years old
    app.given_customer_aged(30)
    # When the customer books 5 tickets
    app.when_customer_books(5)
    # Then the booking is successful
    app.then_booking_succeeds()
    # And 0 seats remain available
    app.then_seats_remaining(0)


# ---------- Failure scenarios ----------

def test_underage_customer_rejected(app):
    # Given a movie has 20 available seats
    app.given_movie_with_seats(20)
    # And a customer is 12 years old
    app.given_customer_aged(12)
    # When the customer books 1 ticket
    app.when_customer_books(1)
    # Then the booking is rejected
    app.then_booking_is_rejected()
    # And 20 seats remain available
    app.then_seats_remaining(20)


@pytest.mark.parametrize("quantity", [0, -1])
def test_invalid_ticket_quantity_rejected(app, quantity):
    # Given a movie has 20 available seats
    app.given_movie_with_seats(20)
    # And a customer is 25 years old
    app.given_customer_aged(25)
    # When the customer books an invalid quantity of tickets
    app.when_customer_books(quantity)
    # Then the booking is rejected
    app.then_booking_is_rejected()
    # And 20 seats remain available
    app.then_seats_remaining(20)


def test_insufficient_seats_rejected(app):
    # Given a movie has 3 available seats
    app.given_movie_with_seats(3)
    # And a customer is 25 years old
    app.given_customer_aged(25)
    # When the customer books 5 tickets
    app.when_customer_books(5)
    # Then the booking is rejected
    app.then_booking_is_rejected()
    # And 3 seats remain available
    app.then_seats_remaining(3)


def test_sold_out_movie_rejected(app):
    # Given a movie has 4 available seats
    app.given_movie_with_seats(4)
    # And the movie is sold out
    app.given_movie_is_sold_out()
    # And a customer is 25 years old
    app.given_customer_aged(25)
    # When the customer books 1 ticket
    app.when_customer_books(1)
    # Then the booking is rejected
    app.then_booking_is_rejected()
    # And 0 seats remain available
    app.then_seats_remaining(0)