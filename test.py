import unittest

from minni import calculate_energy_financials

class TestEnergyFinancials(unittest.TestCase):

    def test_empty_devices_list(self):
        result = calculate_energy_financials([])

        self.assertEqual(
            result,
            (0.0, 0.0, 0.0)
        )

    def test_financials_with_discount(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 30000,
                "status": "Normal"
            },
            {
                "id": "M02",
                "location": "B",
                "old_index": 0,
                "new_index": 25000,
                "status": "Normal"
            }
        ]

        total_kwh, discount, final_cost = (
            calculate_energy_financials(devices)
        )

        self.assertEqual(total_kwh, 55000)
        self.assertEqual(discount, 3.0)

        expected = (
            55000 * 3000 * 0.97
        )

        self.assertEqual(
            final_cost,
            expected
        )

    def test_financials_no_discount(self):
        devices = [
            {
                "id": "M01",
                "location": "A",
                "old_index": 0,
                "new_index": 10000,
                "status": "Normal"
            },
            {
                "id": "M02",
                "location": "B",
                "old_index": 0,
                "new_index": 5000,
                "status": "Normal"
            }
        ]

        total_kwh, discount, final_cost = (
            calculate_energy_financials(devices)
        )

        self.assertEqual(total_kwh, 15000)
        self.assertEqual(discount, 0.0)

        expected = (
            15000 * 3000
        )

        self.assertEqual(
            final_cost,
            expected
        )

if __name__ == "__main__":
    unittest.main()