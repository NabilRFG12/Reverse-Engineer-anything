#!/usr/bin/env python3
import importlib.util
import sys
import unittest

helper_path = sys.argv.pop(1)
spec = importlib.util.spec_from_file_location("hopper_demo_x11", helper_path)
if spec is None or spec.loader is None:
    raise SystemExit("unable to load helper")
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)


class ParseProcStatTests(unittest.TestCase):
    def test_plain_comm(self):
        self.assertEqual(helper.parse_proc_stat("1234 (Hopper) S 1000 1234 1234 0 -1\n"), (1234, 1000))

    def test_comm_with_spaces(self):
        self.assertEqual(
            helper.parse_proc_stat("1234 (Hopper Disassem) S 1000 1234 1234 0 -1\n"), (1234, 1000)
        )

    def test_comm_with_nested_parentheses(self):
        self.assertEqual(helper.parse_proc_stat("42 (foo (bar) baz) R 7 42 42 0 -1\n"), (42, 7))

    def test_comm_ending_in_parenthesis(self):
        self.assertEqual(helper.parse_proc_stat("42 (a) S 9) S 3 42 42 0 -1\n"), (42, 3))

    def test_truncated_stat_is_rejected(self):
        with self.assertRaises((ValueError, IndexError)):
            helper.parse_proc_stat("42 (foo")
        with self.assertRaises((ValueError, IndexError)):
            helper.parse_proc_stat("42 (foo) S")


if __name__ == "__main__":
    unittest.main()
