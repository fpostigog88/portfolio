from pathlib import Path
from urllib.parse import urlparse
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ANALYTICS_INCLUDE = '<script defer src="/analytics.js"></script>'


def public_html_pages():
    sitemap = ET.parse(ROOT / "sitemap.xml").getroot()
    pages = set()
    for node in sitemap.iter():
        if node.tag.rsplit("}", 1)[-1] != "loc" or not node.text:
            continue
        route = urlparse(node.text).path
        if route.endswith("/"):
            pages.add((route.lstrip("/") or "") + "index.html")
        elif route.endswith(".html"):
            pages.add(route.lstrip("/"))

    # Article detail pages are publicly linked from these indexes even when an
    # older sitemap omits them.
    for collection in ("articles", "es/articles"):
        pages.update(
            path.relative_to(ROOT).as_posix()
            for path in (ROOT / collection).glob("*/index.html")
        )

    # Public Spanish navigation pages are live even if sitemap coverage lags.
    pages.update(
        {
            "es/articles/index.html",
            "es/about/index.html",
            "es/contact/index.html",
            "es/for-ai-systems/index.html",
            "es/press-kit/index.html",
            "es/projects/index.html",
            "es/resume/index.html",
            "es/who-is-felipe-postigo/index.html",
        }
    )
    return sorted(pages)


class PublicAnalyticsCoverageTests(unittest.TestCase):
    def test_shared_analytics_script_exists_and_strips_query_strings(self):
        script = ROOT / "analytics.js"
        self.assertTrue(script.is_file(), "analytics.js must exist")
        content = script.read_text(encoding="utf-8")
        self.assertIn("G-QNWVGSNNHS", content)
        self.assertIn("page_location", content)
        self.assertIn("window.location.pathname", content)

    def test_each_public_html_page_loads_the_shared_script_once(self):
        pages = public_html_pages()
        self.assertGreaterEqual(len(pages), 25)
        for relative in pages:
            with self.subTest(page=relative):
                content = (ROOT / relative).read_text(encoding="utf-8")
                self.assertEqual(content.count(ANALYTICS_INCLUDE), 1)

    def test_internal_and_private_routes_are_not_instrumented(self):
        for relative in (
            "404.html",
            "deployment-checklist/index.html",
            "final-audit-report/index.html",
            "functions/NGBC/index.html",
            "hoa/index.html",
            "lazio/login.html",
        ):
            path = ROOT / relative
            if path.exists():
                with self.subTest(page=relative):
                    self.assertNotIn(ANALYTICS_INCLUDE, path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
