import unittest

from solution import longest_valid_parentheses


class ParenthesesTests(unittest.TestCase):
    def test_substrings(self):
        for s, expected in [
            ("(()", 2), (")()())", 4), ("", 0), ("(((", 0), (")))", 0),
            ("()(())", 6), ("()(()", 2), ("())(())", 4),
            ("(" * 15000 + ")" * 15000, 30000),
        ]:
            with self.subTest(s=s):
                self.assertEqual(longest_valid_parentheses(s), expected)
