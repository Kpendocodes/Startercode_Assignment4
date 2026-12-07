Feature: Movie Ticket Booking

Scenario: Successful booking
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 2 tickets
  Then the booking is successful
  And 18 seats remain available

Scenario: Booking all remaining seats
  Given a movie has 5 available seats
  And a customer is 30 years old
  When the customer books 5 tickets
  Then the booking is successful
  And 0 seats remain available

Scenario: Underage customer
  Given a movie has 20 available seats
  And a customer is 12 years old
  When the customer books 1 ticket
  Then the booking is rejected
  And 20 seats remain available

Scenario: Invalid ticket quantity
  Given a movie has 20 available seats
  And a customer is 25 years old
  When the customer books 0 tickets
  Then the booking is rejected
  And 20 seats remain available

Scenario: Insufficient seats
  Given a movie has 3 available seats
  And a customer is 25 years old
  When the customer books 5 tickets
  Then the booking is rejected
  And 3 seats remain available

Scenario: Sold out movie
  Given a movie has 4 available seats
  And the movie is sold out
  And a customer is 25 years old
  When the customer books 1 ticket
  Then the booking is rejected
  And 0 seats remain available