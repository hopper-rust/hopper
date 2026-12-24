"""Tests for what survey.py keeps of a report: python scripts/test_survey.py"""
import unittest

from survey import package, row_of

MOD = {"slug": "demo", "title": "Demo", "downloads": 5}


class RowOf(unittest.TestCase):
    def test_keeps_what_decided_the_verdict(self):
        report = {
            "verdict": "partial",
            "scan": {
                "loader": "fabric",
                "version": "1.2",
                "classes": 7,
                "mapped": [{"status": "direct"}, {"status": "partial"}, {"status": "partial"}],
                "unknown": [],
                "unknown_mixins": ["net.minecraft.A"],
                "requires": [{"id": "cloth-config", "known": True}, {"id": "puzzleslib", "known": False}],
                "other_code": [{"package": "net.caffeinemc.mods", "classes": ["net.caffeinemc.mods.A"]}],
            },
        }
        self.assertEqual(row_of(MOD, report), {
            **MOD, "verdict": "partial", "loader": "fabric", "unknown": 0, "error": None, "version": "1.2", "classes": 7,
            "direct": 1, "partial": 2, "unknown_mixins": 1, "needs": ["puzzleslib"], "uses": ["net.caffeinemc.mods"],
        })

    def test_a_mod_that_was_not_read_has_no_classes(self):
        for report in ({"verdict": "cant_port", "scan": None}, {"error": "timed out"}):
            self.assertNotIn("classes", row_of(MOD, report))
        self.assertEqual(row_of(MOD, {"error": "timed out"})["verdict"], "error")

    def test_a_read_mod_without_classes_still_says_so(self):
        self.assertEqual(row_of(MOD, {"verdict": "partial", "scan": {"classes": 0}})["classes"], 0)


class Package(unittest.TestCase):
    def test_is_the_first_three_names(self):
        self.assertEqual(package("net.caffeinemc.mods.sodium.api.Options"), "net.caffeinemc.mods")
        self.assertEqual(package("dev.ryanhcode.Sable$Part"), "dev.ryanhcode")
        self.assertEqual(package("Demo"), "Demo")


if __name__ == "__main__":
    unittest.main()
