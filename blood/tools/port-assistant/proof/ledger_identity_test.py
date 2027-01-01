#!/usr/bin/env python3
"""Cheap negative tests for the only noncanonical ledger resolution path."""
import unittest
from scan_ledger import indexed, resolve


class IdentityTests(unittest.TestCase):
    def setUp(self):
        self.row = {"rust_symbol": "Sink as Write::send", "rust_line": "81"}
        self.impl = {"rust_symbol": "<Sink<T> as Write>::send",
                     "trait_ledger_alias": self.row["rust_symbol"], "declaration_line": 81}

    def test_alias_needs_exact_line_and_unique_candidate(self):
        self.assertEqual(resolve(self.row, *indexed([self.impl])), (self.impl, "unique_trait_alias_and_line"))

    def test_stale_line_is_not_enough(self):
        moved = {**self.row, "rust_line": "82"}
        self.assertEqual(resolve(moved, *indexed([self.impl])), (None, "trait alias moved"))

    def test_two_generic_specializations_never_collapse(self):
        other = {**self.impl, "rust_symbol": "<Sink<u8> as Write>::send", "declaration_line": 105}
        self.assertEqual(resolve(self.row, *indexed([self.impl, other])), (None, "ambiguous trait alias"))

    def test_canonical_duplicates_do_not_fall_back_to_aliases(self):
        dup = {**self.impl, "rust_symbol": self.row["rust_symbol"]}
        self.assertEqual(resolve(self.row, *indexed([self.impl, dup, dup])), (None, "ambiguous canonical symbol"))

    def test_canonical_match_takes_priority(self):
        exact = {**self.impl, "rust_symbol": self.row["rust_symbol"]}
        self.assertEqual(resolve(self.row, *indexed([self.impl, exact])), (exact, "canonical"))


if __name__ == "__main__":
    unittest.main()
