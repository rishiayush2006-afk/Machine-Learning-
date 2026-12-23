"""Unit tests for basic website content extraction."""

import unittest

from app.scraper import extract_website_content, validate_url


class WebsiteExtractionTests(unittest.TestCase):
    def test_extracts_title_and_visible_text(self):
        html = """
        <html>
          <head><title>Example Company</title></head>
          <body>
            <nav>Navigation should be removed</nav>
            <main>
              <h1>About us</h1>
              <p>We build helpful software.</p>
              <script>Ignore this script</script>
            </main>
            <footer>Footer should be removed</footer>
          </body>
        </html>
        """

        result = extract_website_content(html, "https://example.com")

        self.assertEqual(result.title, "Example Company")
        self.assertIn("About us", result.text)
        self.assertIn("helpful software", result.text)
        self.assertNotIn("Ignore this script", result.text)
        self.assertNotIn("Navigation should be removed", result.text)
        self.assertNotIn("Footer should be removed", result.text)

    def test_rejects_url_without_http_scheme(self):
        with self.assertRaises(ValueError):
            validate_url("ftp://example.com")

    def test_rejects_url_without_hostname(self):
        with self.assertRaises(ValueError):
            validate_url("https://")


if __name__ == "__main__":
    unittest.main()
