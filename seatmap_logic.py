SEATS_PER_ROW = 10
def is_blocked(row, seat_number):
    """Return True when a seat is blocked by the given theatre rules."""
    return (row in "CDEF" and seat_number == 5) or (
        row == "H" and (seat_number == 1 or seat_number == 10)
    )


def create_seat_map(reverse_rows=False):
    """Build the seat map using nested for loops and count each seat type."""
    seat_map = []
    available = 0
    blocked = 0

    # The outer loop controls rows A to H.
    for i in range(8):
        row = chr(65 + i)

        # The inner loop controls seats 1 to 10.
        row_seats = []
        for seat_number in range(1, SEATS_PER_ROW + 1):
            if is_blocked(row, seat_number):
                row_seats.append({"label": "[XX]", "blocked": True})
                blocked += 1
            else:
                row_seats.append(
                    {"label": row + str(seat_number), "blocked": False}
                )
                available += 1

        seat_map.append((row, row_seats))

    # Reverse only the display order. The seat rules stay unchanged.
    if reverse_rows:
        seat_map.reverse()

    return seat_map, available, blocked
