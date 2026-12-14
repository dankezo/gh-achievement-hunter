import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import hunter

SAMPLE = """
<a href="/u?achievement=quickdraw&amp;tab=achievements">
<img alt="Achievement: Quickdraw" class="achievement-badge-sidebar"></a>
<a href="/u?achievement=pull-shark&amp;tab=achievements">
<img alt="Achievement: Pull Shark" class="achievement-badge-sidebar">
<span class="achievement-tier-label achievement-tier-label--bronze">x2</span></a>
<a href="/u?achievement=pair-extraordinaire&amp;tab=achievements">
<img alt="Achievement: Pair Extraordinaire" class="achievement-badge-sidebar"></a>
"""


class ParseBadges(unittest.TestCase):
    def test_badges_and_tier(self):
        self.assertEqual(hunter.parse_badges(SAMPLE), {
            "quickdraw": None,
            "pull-shark": "bronze",
            "pair-extraordinaire": None,
        })

    def test_empty(self):
        self.assertEqual(hunter.parse_badges("<html>no badges</html>"), {})

    def test_tier_not_stolen_from_next_badge(self):
        html = ('achievement=yolo x achievement=pull-shark '
                'achievement-tier-label--gold')
        self.assertEqual(hunter.parse_badges(html),
                         {"yolo": None, "pull-shark": "gold"})


class Tiers(unittest.TestCase):
    def test_pull_shark(self):
        th = hunter.ACHIEVEMENTS["pull-shark"][1]
        self.assertEqual(hunter.tier_for(1, th), -1)
        self.assertEqual(hunter.tier_for(36, th), 1)   # bronze
        self.assertEqual(hunter.next_gap(36, th), (128, 92))
        self.assertEqual(hunter.next_gap(2000, th), (None, 0))


class Plan(unittest.TestCase):
    def test_plan_skips_owned(self):
        r = {"username": "x", "badges": {"quickdraw": None, "yolo": None},
             "merged_prs": 0, "top_repo": None, "top_stars": None, "warnings": []}
        out = hunter.plan(r)
        self.assertNotIn("Quickdraw:", out)
        self.assertIn("Galaxy Brain:", out)


if __name__ == "__main__":
    unittest.main()


class ArchiveBadgeTest(unittest.TestCase):
    def test_archive_badge_parsed_and_reported(self):
        html = '<a href="/?achievement=arctic-code-vault-contributor">x</a>'
        badges = hunter.parse_badges(html)
        self.assertIn("arctic-code-vault-contributor", badges)
        r = {"username": "x", "badges": badges, "merged_prs": None,
             "top_repo": None, "top_stars": None, "warnings": []}
        self.assertIn("Archive badges:", hunter.report(r))

    def test_finishing_touch_listed(self):
        self.assertIn("finishing-touch", hunter.ACHIEVEMENTS)
