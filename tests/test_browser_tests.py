import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import browser_tests  # noqa: E402


class ParseResults(unittest.TestCase):
    def test_all_passed(self):
        dom = '<div id="out"><h1>33/33 passed</h1><div style="color:green">✓ a</div></div>'
        self.assertEqual(browser_tests.parse_results(dom), (33, 33, []))

    def test_failures_are_listed(self):
        dom = ('<h1>1/2 passed</h1><div style="color:green">✓ ok one</div>'
               '<div style="color:crimson">✗ badge gate — expected 75, got &lt;none&gt;</div>')
        self.assertEqual(browser_tests.parse_results(dom),
                         (1, 2, ["✗ badge gate — expected 75, got <none>"]))

    def test_unfinished_page(self):
        self.assertIsNone(browser_tests.parse_results('<div id="out">Running…</div>'))


if __name__ == "__main__":
    unittest.main()
