import datetime
import unittest

import main


class GenNumbersTest(unittest.TestCase):
    def test_standard_ticket_format(self):
        ticket = main.gen_ticket(seed=12345)

        self.assertEqual(len(ticket["front"]), 5)
        self.assertEqual(len(set(ticket["front"])), 5)
        self.assertTrue(all(1 <= int(number) <= 35 for number in ticket["front"]))

        self.assertEqual(len(ticket["back"]), 2)
        self.assertEqual(len(set(ticket["back"])), 2)
        self.assertTrue(all(1 <= int(number) <= 12 for number in ticket["back"]))

    def test_ticket_is_reproducible_with_seed(self):
        self.assertEqual(main.gen_ticket(seed=12345), main.gen_ticket(seed=12345))

    def test_invalid_ticket_count_is_rejected(self):
        with self.assertRaises(ValueError):
            main.gen_daily_tickets(n=0)
        with self.assertRaises(ValueError):
            main.gen_daily_tickets(n=100)

    def test_draw_period_is_stable(self):
        tuesday = datetime.date(2026, 12, 15)
        wednesday = datetime.date(2026, 12, 16)
        saturday = datetime.date(2026, 12, 19)

        self.assertEqual(main.next_draw_date(tuesday), wednesday)
        self.assertEqual(main.next_draw_date(wednesday), wednesday)
        self.assertEqual(main.next_draw_date(saturday), saturday)
        self.assertEqual(
            main.gen_daily_tickets(10, tuesday, by_draw=True),
            main.gen_daily_tickets(10, wednesday, by_draw=True),
        )


if __name__ == "__main__":
    unittest.main()
