# SPDX-FileCopyrightText: 2026 Keilbot contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
import unittest

import check_glossary as cg

HEAD = "## 2. Scene terms\n\n| Term | Variants | Meaning | Region or usage | Added by |\n|---|---|---|---|---|\n"


class Format(unittest.TestCase):
    def test_good_table(self):
        text = HEAD + "| Bude | Zimmer | A room. | general | Example Assistant |\n| Fux | - | A new member. | general | Example Assistant |\n"
        self.assertEqual(cg.check(text), [])

    def test_empty_cell_duplicate_order_and_link(self):
        text = HEAD + ("| Fux | | A new member. | general | X |\n"
                       "| Bude | Zimmer | See https://example.org | general | X |\n"
                       "| fux | - | Again. | general | X |\n")
        problems = " ".join(cg.check(text))
        for word in ("empty cell", "links", "duplicate", "alphabetical"):
            self.assertIn(word, problems)

    def test_wrong_header(self):
        self.assertTrue(cg.check("## 2. Scene terms\n\n| Term | Meaning |\n|---|---|\n"))


if __name__ == "__main__":
    unittest.main()
