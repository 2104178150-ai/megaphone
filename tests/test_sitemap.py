"""docs/sitemap.xml must list every page under docs/ by its canonical URL, and nothing else.

Search engines read the sitemap to find pages that nothing links to yet. When a page is added
under docs/ (an index.html in a new folder), add it to the sitemap too, or this test fails.
"""
import glob
import os
import unittest
from html.parser import HTMLParser
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}


class _Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonical = None
        self.alternates = set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag != "link":
            return
        if a.get("rel") == "canonical":
            self.canonical = a.get("href")
        elif a.get("rel") == "alternate" and a.get("hreflang"):
            self.alternates.add((a["hreflang"], a.get("href")))


def page_links(path):
    parser = _Links()
    parser.feed(open(path, encoding="utf-8").read())
    return parser


class SitemapTest(unittest.TestCase):
    def setUp(self):
        self.tree = ET.parse(os.path.join(DOCS, "sitemap.xml"))
        self.urls = [u.findtext("s:loc", namespaces=NS) for u in self.tree.getroot().findall("s:url", NS)]

    def test_lists_every_page_by_canonical_url(self):
        pages = sorted(glob.glob(os.path.join(DOCS, "**", "index.html"), recursive=True))
        self.assertTrue(pages)
        expected = []
        for path in pages:
            links = page_links(path)
            self.assertIsNotNone(links.canonical, "no canonical link in " + os.path.relpath(path, ROOT))
            expected.append(links.canonical)
        self.assertEqual(sorted(self.urls), sorted(expected))

    def test_lastmod_and_alternates_match_the_pages(self):
        pages = {page_links(p).canonical: page_links(p)
                 for p in glob.glob(os.path.join(DOCS, "**", "index.html"), recursive=True)}
        for u in self.tree.getroot().findall("s:url", NS):
            loc = u.findtext("s:loc", namespaces=NS)
            with self.subTest(url=loc):
                self.assertRegex(u.findtext("s:lastmod", namespaces=NS) or "", r"^\d{4}-\d{2}-\d{2}$")
                self.assertIn(loc, pages)
                alts = {(a.get("hreflang"), a.get("href")) for a in u.findall("x:link", NS)}
                self.assertEqual(alts, pages[loc].alternates)


if __name__ == "__main__":
    unittest.main()
