import unittest
from scripts.rank_notes import count, rank


class RankNotes(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(count("1.2万+"), (12000, True))
        self.assertEqual(count("2,500"), (2500, False))
        self.assertEqual(count("赞"), (None, False))

    def test_filter_and_recover(self):
        rows = [{"id": "a", "type": "image", "likes": n} for n in ["赞", "9", "9"]]
        rows += [{"id": "b", "type": "video", "likes": "9万"},
                 {"id": "c", "type": "image", "likes": None}]
        result = rank(rows)
        self.assertEqual([row["id"] for row in result["top"]], ["a"])
        self.assertEqual(result["missing"], ["c"])

    def test_stable_tie(self):
        rows = [dict(id=str(i), type="image", likes=100) for i in range(12)]
        result = rank(rows)
        self.assertTrue(result["tied_at_cutoff"])
        self.assertEqual([r["id"] for r in result["top"]], [str(i) for i in range(10)])
