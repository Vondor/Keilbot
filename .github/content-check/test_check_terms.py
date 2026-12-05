# SPDX-FileCopyrightText: 2026 Keilbot contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
# WARNING: these tests contain slurs on purpose, to prove the check finds them.
"""Tests for check_terms.py. Run: python3 -m unittest discover -s .github/content-check"""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

import check_terms as ct


class Blocked(unittest.TestCase):
    def setUp(self):
        self.c = ct.Checker.default()

    def cats(self, text, path="notes.md"):
        return {(f.kind, f.category)
                for f in self.c.check_file_lines(path, [(1, text)])}

    def test_english_slurs_and_threats(self):
        self.assertIn(("blocked", "racism"), self.cats("you are a nigger"))
        self.assertIn(("blocked", "homophobia"), self.cats("Faggots everywhere"))
        self.assertIn(("blocked", "harassment"), self.cats("just kill yourself"))
        self.assertIn(("blocked", "harassment"), self.cats("I'll find you"))

    def test_german_slurs_with_umlauts_and_compounds(self):
        self.assertIn(("blocked", "racism"), self.cats("Diese Kümmeltürken"))
        self.assertIn(("blocked", "racism"), self.cats("KUEMMELTUERKE"))
        self.assertIn(("blocked", "racism"), self.cats("Negerkuss"))
        self.assertIn(("blocked", "harassment"),
                      self.cats("Geh doch zurück in dein Land"))
        self.assertIn(("blocked", "sexism"), self.cats("blöde Schlampe"))

    def test_violent_extremism(self):
        self.assertIn(("blocked", "extremism"),
                      self.cats("Meine Ehre heißt Treue"))
        self.assertIn(("blocked", "extremism"), self.cats("Tod allen Juden"))

    def test_political_opinions_are_not_blocked_by_words(self):
        for text in ["Feminismus", "feminist", "konservativ", "Partei",
                     "Deutschland ist ein Land", "kill all processes"]:
            self.assertEqual(self.cats(text), set(), text)

    def test_symbols_read_as_letters(self):
        self.assertIn(("blocked", "racism"), self.cats("n1gg3r"))
        self.assertIn(("blocked", "ableism"), self.cats("what a r3tard"))

    def test_no_false_positives_on_ordinary_words(self):
        for text in [
            "Niger and Nigeria are countries",
            "Scunthorpe is a town",
            "flame retardant coating",
            "Spickzettel und spicken",
            "Wir haben eine Kanalisation",
            "Grenzen und Ausländerbehörde",
            "Transport und Transaktion",
            "Hurrikan, Huhn",
            "Rasse is not a field we store",
            "the class names are skipped",
        ]:
            self.assertEqual(self.cats(text), set(), text)

    def test_allow_marker(self):
        self.assertEqual(
            self.cats("Zigeunerschnitzel was renamed  content-check: allow history"),
            set())

    def test_issue_text_ignores_allow_marker(self):
        found = self.c.check_text(
            "title\nZigeuner content-check: allow", "#5")
        self.assertEqual([(f.category, f.line) for f in found], [("racism", 2)])

    def test_own_directory_is_skipped(self):
        self.assertEqual(
            self.c.check_file_lines(".github/content-check/x.txt",
                                    [(1, "nigger")]), [])


class ProtectedTraits(unittest.TestCase):
    def setUp(self):
        self.c = ct.Checker.default()

    def cats(self, text, path="src/screening.py"):
        return {f.category for f in self.c.check_file_lines(path, [(1, text)])
                if f.kind == "protected"}

    def test_identifiers_in_code(self):
        self.assertEqual(self.cats("score += w * applicant.nationality"),
                         {"origin"})
        self.assertEqual(self.cats("if (applicantGender === 'f')"), {"gender"})
        self.assertEqual(self.cats("age = today - a.birth_date"), {"age"})
        self.assertEqual(self.cats("if applicantAge < 30:"), {"age"})
        self.assertEqual(self.cats("bewerber_alter = 30"), {"age"})
        self.assertEqual(self.cats("let herkunft = form.get('Herkunft')"),
                         {"origin"})
        self.assertEqual(self.cats("x = profile.muttersprache"), {"origin"})
        self.assertEqual(self.cats("hat_behinderung = True"), {"disability"})

    def test_not_in_prose_or_comments(self):
        self.assertEqual(self.cats("We never store nationality.", "docs/a.md"),
                         set())
        self.assertEqual(self.cats("# never read gender here"), set())
        self.assertEqual(self.cats("// no age checks"), set())

    def test_no_false_positives_in_code(self):
        for text in [
            "avoid a race condition in the queue",
            "headers['Cache-Control'] = 'max-age=60'",
            "page = usage.average(stage)",
            "button.disabled = True",
            "db = MongoClient()",
            "international_dialling_code = '+49'",
            "trace_id = new_trace()",
            "age = time.time() - event_time",
            "if listing_age > MAX_AGE:",
        ]:
            self.assertEqual(self.cats(text), set(), text)

    def test_allow_marker_in_code(self):
        self.assertEqual(
            self.cats("del data['religion']  # content-check: allow strips it"),
            set())


class Diff(unittest.TestCase):
    DIFF = (
        "diff --git a/src/a.py b/src/a.py\n"
        "--- a/src/a.py\n"
        "+++ b/src/a.py\n"
        "@@ -3,0 +4,2 @@ def f():\n"
        "+    x = 1\n"
        "+    return applicant.religion\n"
        "diff --git a/old.md b/old.md\n"
        "--- a/old.md\n"
        "+++ /dev/null\n"
        "@@ -1 +0,0 @@\n"
        "-gone\n"
    )

    def test_added_lines_with_numbers(self):
        self.assertEqual(ct.added_lines(self.DIFF),
                         {"src/a.py": [(4, "    x = 1"),
                                       (5, "    return applicant.religion")]})

    def test_end_to_end_on_a_git_repository(self):
        with tempfile.TemporaryDirectory() as repo:
            def run(*args):
                subprocess.run(["git", "-C", repo, *args], check=True,
                               capture_output=True)
            run("init", "-q")
            run("config", "user.email", "test@example.invalid")
            run("config", "user.name", "Test")
            Path(repo, "a.py").write_text("x = 1\n")
            run("add", ".")
            run("commit", "-qm", "base")
            base = subprocess.check_output(
                ["git", "-C", repo, "rev-parse", "HEAD"], text=True).strip()
            Path(repo, "a.py").write_text("x = 1\ny = person.gender\n")
            run("commit", "-qam", "head")
            env = {k: v for k, v in os.environ.items()
                   if k not in ("GITHUB_ACTIONS", "GITHUB_STEP_SUMMARY")}
            result = subprocess.run(
                ["python3", str(ct.HERE / "check_terms.py"), "diff",
                 "--repo", repo, "--base", base, "--head", "HEAD"],
                capture_output=True, text=True, env=env)
            self.assertEqual(result.returncode, 1)
            self.assertIn("a.py:2:", result.stdout)


class Events(unittest.TestCase):
    def test_issue_comment_and_pr(self):
        self.assertEqual(
            ct.event_texts({"issue": {"number": 3}, "comment": {"body": "hi"}}),
            ("hi", "comment on #3"))
        self.assertEqual(
            ct.event_texts({"pull_request": {"number": 7, "title": "T",
                                             "body": None}}),
            ("T\n", "#7"))
        self.assertIsNone(ct.event_texts({"ref": "main"}))

    def test_event_mode_exit_code(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json",
                                         delete=False) as f:
            json.dump({"issue": {"number": 1, "title": "Bug",
                                 "body": "du Spast"}}, f)
        try:
            self.assertEqual(ct.main(["event", "--event", f.name]), 1)
        finally:
            os.unlink(f.name)


if __name__ == "__main__":
    unittest.main()
