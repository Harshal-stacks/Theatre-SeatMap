import unittest

from seatmap_logic import create_seat_map


class SeatMapTests(unittest.TestCase):
    def test_total_available_and_blocked_counts(self):
        seat_map, available, blocked = create_seat_map()
        self.assertEqual(len(seat_map), 8)
        self.assertEqual(available + blocked, 80)
        self.assertEqual(available, 74)
        self.assertEqual(blocked, 6)

    def test_required_seats_are_blocked(self):
        seat_map, _, _ = create_seat_map()
        rows = {row: seats for row, seats in seat_map}

        for row in "CDEF":
            self.assertTrue(rows[row][4]["blocked"])
        self.assertTrue(rows["H"][0]["blocked"])
        self.assertTrue(rows["H"][9]["blocked"])

    def test_other_seats_are_available(self):
        seat_map, _, _ = create_seat_map()
        rows = {row: seats for row, seats in seat_map}
        self.assertFalse(rows["A"][0]["blocked"])
        self.assertFalse(rows["H"][1]["blocked"])

    def test_reverse_order_changes_only_display_order(self):
        normal_map, normal_available, normal_blocked = create_seat_map()
        reverse_map, reverse_available, reverse_blocked = create_seat_map(
            reverse_rows=True
        )
        self.assertEqual([row for row, _ in normal_map], list("ABCDEFGH"))
        self.assertEqual([row for row, _ in reverse_map], list("HGFEDCBA"))
        self.assertEqual((normal_available, normal_blocked), (74, 6))
        self.assertEqual((reverse_available, reverse_blocked), (74, 6))


if __name__ == "__main__":
    unittest.main()



