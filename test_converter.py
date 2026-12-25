import unittest

import converter


class ConverterTests(unittest.TestCase):
    def test_known_values(self):
        for value, source, target, expected in (
                (5, "km", "m", 5000), (1, "mi", "km", 1.609344), (12, "in", "ft", 1),
                (1, "kg", "lb", 2.2046226), (90, "min", "h", 1.5),
                (100, "c", "f", 212), (32, "f", "c", 0), (0, "k", "c", -273.15)):
            with self.subTest(source=source, target=target):
                self.assertAlmostEqual(converter.convert(value, source, target), expected)

    def test_there_and_back(self):
        for units in converter.UNITS.values():
            for a in units:
                for b in units:
                    there = converter.convert(7, a, b)
                    self.assertAlmostEqual(converter.convert(there, b, a), 7)

    def test_number_types(self):
        self.assertIsInstance(converter.to_number("5"), int)
        self.assertIsInstance(converter.to_number("5.0"), float)

    def test_parse(self):
        self.assertEqual(converter.parse("5 KM to mi"), (5, "km", "mi"))
        self.assertEqual(converter.parse("2.5 ft in in"), (2.5, "ft", "in"))
        for text in ("", "5 km", "x km to mi", "nan km to mi", "5 km and mi"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                converter.parse(text)

    def test_rejects_bad_conversions(self):
        for args in ((1, "km", "kg"), (1, "c", "m"), (1, "parsec", "m"), (-1, "k", "c")):
            with self.subTest(args=args), self.assertRaises(ValueError):
                converter.convert(*args)

    def test_tidy(self):
        for value, expected in ((3.1068559, "3.10686"), (5000.0, "5000"), (0, "0"),
                                (1234567.8, "1234570"), (0.000123456789, "0.000123457"),
                                (-40.0, "-40")):
            with self.subTest(value=value):
                self.assertEqual(converter.tidy(value), expected)


if __name__ == "__main__":
    unittest.main()
