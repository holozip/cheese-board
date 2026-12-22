import unittest

from cheese import visible_badges


class BadgeTests(unittest.TestCase):
    def test_reads_cards_once_and_ignores_sidebar(self):
        page = """
        <a href="?achievement=yolo">YOLO</a>
        <details data-achievement-slug="yolo"></details>
        <details data-achievement-slug="pull-shark"></details>
        """
        self.assertEqual(visible_badges(page), ["yolo", "pull-shark"])

    def test_empty_board(self):
        self.assertEqual(visible_badges("<h2>Earned achievements</h2>"), [])

    def test_missing_board(self):
        with self.assertRaises(ValueError):
            visible_badges("<h1>Sign in</h1>")
