import unittest
from model import CASE, plan, cases, grid


class Friday(unittest.TestCase):
    def test_baseline(self):
        self.assertEqual(plan(0,0),dict(ready=132,selected="BC",verified="BC",
                                        A=77,B=5,C=5,total=87,on_time=2,urgent_on_time=1,
                                        late_A=72,late_B=0,late_C=0))

    def test_faster_summary_same_schedule(self):
        original, summary = plan(0,0), plan(18,8)
        self.assertEqual(summary,dict(original,ready=122))

    def test_equal_outcomes_for_feed_and_extraction(self):
        self.assertEqual(plan(24,0),plan())
        self.assertEqual(plan()["ready"],108)
        self.assertEqual(plan()["verified"],"AB")

    def test_inclusive_deadline(self):
        self.assertEqual(plan(rework=12)["selected"],"AB")
        self.assertEqual(plan(rework=13)["selected"],"BC")

    def test_displaced_change(self):
        b,a = plan(0,0),plan()
        self.assertEqual([b[k]-a[k] for k in "ABC"],[72,0,-72])
        self.assertEqual(a["total"],b["total"])
        self.assertEqual(a["on_time"],3)

    def test_inconclusive_stays_open(self):
        self.assertEqual(plan(passes=False),dict(ready=108,selected="AB",verified="B",
                                                  A=77,B=5,C=77,total=159,on_time=2,urgent_on_time=1,
                                                  late_A=72,late_B=0,late_C=0))

    def test_unfilled_slot(self):
        self.assertEqual(plan(slots=3)["total"],15)
        self.assertEqual(plan(0,0,slots=3)["total"],87)

    def test_single_slot_displaces_an_equal_deadline(self):
        self.assertEqual(plan(slots=1)["selected"],"A")
        self.assertEqual(plan(0,0,slots=1)["selected"],"B")
        self.assertEqual(plan(slots=1)["on_time"],plan(0,0,slots=1)["on_time"])

    def test_later_board_removes_advantage(self):
        self.assertEqual(plan(0,0,cutoff=132)["verified"],plan()["verified"])

    def test_two_minute_gap(self):
        self.assertEqual(plan(18,8,cutoff=122)["selected"],"AB")

    def test_exhaustive_deadline_grid(self):
        cells=list(grid())
        self.assertEqual(len(cells),1891)
        self.assertEqual(sum("A" in r["selected"] for r in cells),1054)
        for r in cells:
            self.assertEqual("A" in r["selected"],r["saved"]-r["extra"] >= 12)

    def test_rework_can_reverse_advantage(self):
        self.assertEqual(plan(0,0,cutoff=135)["selected"],"AB")
        self.assertEqual(plan(32,8,28,cutoff=135)["selected"],"BC")

    def test_capacity_and_verified_subset(self):
        for n in (1,2,3):
            for t in range(100,161):
                for p in (True,False):
                    s=plan(slots=n,cutoff=t,passes=p)
                    self.assertLessEqual(len(s["selected"]),n)
                    self.assertTrue(set(s["verified"]) <= set(s["selected"]))
                    self.assertEqual(s["total"],231-72*len(s["verified"]))

    def test_monday_slips_one_hour(self):
        rules, extract = plan(0,0,monday_delay=1),plan(monday_delay=1)
        for row in (rules,extract):
            self.assertEqual((row["total"],row["on_time"]),(88,2))
        self.assertEqual((rules["verified"],extract["verified"]),("BC","AB"))

    def test_equal_counts_different_costs(self):
        rules, ai = plan(0,0,monday_delay=1), plan(monday_delay=1)
        self.assertEqual((rules["late_A"], rules["urgent_on_time"]), (73,1))
        self.assertEqual((ai["late_C"], ai["urgent_on_time"]), (1,2))

    def test_unverified_only_slot(self):
        r = plan(slots=1, passes=False)
        self.assertEqual((r["selected"],r["verified"],r["total"],r["on_time"]),("A","",231,1))

    def test_tied_verifications_different_bookings(self):
        ai, feed = plan(slots=3, rework=13, passes=False), plan(24,0,slots=3,passes=False)
        self.assertEqual(ai["verified"],feed["verified"])
        self.assertNotEqual(ai["selected"],feed["selected"])

    def test_reject_unrepresentable_inputs(self):
        for args in [dict(extra=5000),dict(saved=61),dict(rework=41),dict(cutoff=100.5),
                     dict(passes=1),dict(monday_delay=True),dict(slots=2.5)]:
            with self.assertRaises(ValueError):
                plan(**args)

    def test_case_inputs(self):
        self.assertEqual(len(list(cases())),6)
        self.assertEqual(CASE["changes"][0]["ready"],plan(0,0)["ready"])
        for args in (dict(saved=74),dict(extra=-1),dict(slots=4),dict(cutoff=200)):
            with self.assertRaises(ValueError):
                plan(**args)


if __name__ == "__main__":
    unittest.main()
