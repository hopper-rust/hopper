"""Regression tests for the common-schema checker QA harness."""
import unittest
from compare import differences


def valid_report():
    return {'exit': 0, 'stderr': '', 'json': {
        'license': {'id': 'MIT', 'verdict': 'ok', 'reason': 'open'},
        'scan': None, 'verdict': 'cant_port', 'summary': 'test',
    }}


class CompareTest(unittest.TestCase):
    def test_equal_valid_reports(self):
        self.assertEqual(differences(valid_report(), valid_report()), {})

    def test_invalid_success_not_exact_on_either_side(self):
        for bad in ({'output': 'not json'}, {'json': {}}, {'json': None},
                    {'json': []}, {'json': {'scan': None}}, {'json': {'license': {}}}):
            with self.subTest(bad=bad):
                record = {'exit': 0, 'stderr': '', **bad}
                self.assertIn('blood.invalid_report', differences(valid_report(), record))
                self.assertIn('rust.invalid_report', differences(record, valid_report()))
                self.assertEqual(set(differences(record, record)),
                                 {'blood.invalid_report', 'rust.invalid_report'})

    def test_nonzero_expected_same_diagnostic(self):
        r = {'exit': 1, 'stderr': 'invalid JAR'}
        self.assertEqual(differences(r, r), {})

    def test_two_timeouts_are_not_a_match(self):
        r = {'exit': 124, 'stderr': 'timeout', 'timeout': True}
        self.assertEqual(set(differences(r, r)), {'rust.timeout', 'blood.timeout'})

    def test_invalid_scan_cannot_be_normalized_to_match(self):
        record = valid_report()
        record['json']['scan'] = {}
        self.assertIn('rust.invalid_report', differences(record, valid_report()))


if __name__ == '__main__':
    unittest.main()
