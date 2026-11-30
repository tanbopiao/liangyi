"""两仪算子测试：判定、重判拒绝、翻转、守衡复核、二分不重不漏。"""

import unittest

from liangyi import (
    YIN,
    YANG,
    LiangyiError,
    LiangyiPartition,
    split,
)


class TestSplit(unittest.TestCase):
    def test_split_exhaustive(self):
        yin, yang = split([1, 2, 3, 4], lambda x: x % 2 == 0)
        self.assertEqual(yin, [1, 3])
        self.assertEqual(yang, [2, 4])

    def test_split_no_overlap_no_loss(self):
        items = ["a", "b", "c", "d", "e"]
        yin, yang = split(items, lambda s: s > "c")
        self.assertEqual(sorted(yin + yang), sorted(items))
        self.assertEqual(set(yin) & set(yang), set())

    def test_split_empty(self):
        self.assertEqual(split([], lambda x: True), ([], []))


class TestJudge(unittest.TestCase):
    def test_judge_ok(self):
        p = LiangyiPartition()
        p.judge("a", True)
        p.judge("b", False)
        self.assertEqual(p.side_of("a"), YANG)
        self.assertEqual(p.side_of("b"), YIN)

    def test_judge_empty_id_rejected(self):
        with self.assertRaises(LiangyiError):
            LiangyiPartition().judge("", True)

    def test_rejudge_rejected(self):
        p = LiangyiPartition()
        p.judge("a", False)
        with self.assertRaises(LiangyiError):
            p.judge("a", True)
        self.assertEqual(p.side_of("a"), YIN)  # 只增不覆盖


class TestToggle(unittest.TestCase):
    def test_toggle_both_ways(self):
        p = LiangyiPartition()
        p.judge("a", False)
        self.assertEqual(p.toggle("a"), YANG)  # 阴生阳
        self.assertEqual(p.toggle("a"), YIN)   # 阳生阴

    def test_toggle_unjudged_rejected(self):
        with self.assertRaises(LiangyiError):
            LiangyiPartition().toggle("ghost")


class TestVerifyAndViews(unittest.TestCase):
    def test_empty_verify(self):
        ok, _ = LiangyiPartition().verify()
        self.assertTrue(ok)

    def test_verify_detail_counts(self):
        p = LiangyiPartition()
        p.judge("a", True)
        p.judge("b", True)
        p.judge("c", False)
        ok, detail = p.verify()
        self.assertTrue(ok)
        self.assertIn("阴 1", detail)
        self.assertIn("阳 2", detail)

    def test_yin_yang_sorted_views(self):
        p = LiangyiPartition()
        for i, flag in (("n3", True), ("n1", False), ("n2", False), ("n4", True)):
            p.judge(i, flag)
        self.assertEqual(p.yin(), ["n1", "n2"])
        self.assertEqual(p.yang(), ["n3", "n4"])
        self.assertEqual(p.counts(), (2, 2))

    def test_side_of_unjudged_rejected(self):
        with self.assertRaises(LiangyiError):
            LiangyiPartition().side_of("ghost")


if __name__ == "__main__":
    unittest.main()
