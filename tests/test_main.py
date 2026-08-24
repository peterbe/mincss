"""
Regression test for GH issue #53 (peterbe/mincss):

    OSError: [Errno 22] Invalid argument: './output\\banner-styles.css?v=...'

main.run() derived the output filename for a downloaded CSS link
directly from `link.href.split('/')[-1]`, which includes the URL's
query string verbatim. Characters like '?' and '=' are not valid in
Windows filenames, so writing that file raised OSError (Windows) or
produced a surprising/wrong filename (POSIX, where '?' is legal but
clearly not intended to be part of a filename).

filename_from_href() now parses the URL properly and uses only the
path's basename, dropping the query string and fragment.
"""

import unittest

from mincss.main import filename_from_href


class FilenameFromHrefTest(unittest.TestCase):
    def test_strips_query_string(self):
        href = "http://example.com/static/css/banner-styles.css?v=1516052760.0"
        self.assertEqual(filename_from_href(href), "banner-styles.css")

    def test_strips_query_string_and_fragment(self):
        href = "http://example.com/style.css?v=1#section"
        self.assertEqual(filename_from_href(href), "style.css")

    def test_plain_url_without_query_string_unaffected(self):
        href = "http://example.com/static/css/plain.css"
        self.assertEqual(filename_from_href(href), "plain.css")

    def test_relative_path_url(self):
        href = "/static/css/relative.css?v=2"
        self.assertEqual(filename_from_href(href), "relative.css")


if __name__ == "__main__":
    unittest.main()
