import os
import tempfile
import unittest
from unittest.mock import patch

os.environ.setdefault("REPO", "nikomarinovic/awesome-links")

import contributors


class ContributorsTests(unittest.TestCase):
    def test_issue_submitters_are_shown_even_when_commit_contributors_are_capped(self):
        with tempfile.TemporaryDirectory() as directory:
            with open(os.path.join(directory, "README.md"), "w", encoding="utf-8") as file:
                file.write("<!-- CONTRIBUTORS:START -->\n<!-- CONTRIBUTORS:END -->\n")
            previous_directory = os.getcwd()
            try:
                os.chdir(directory)
                with (
                    patch("contributors.contributors", return_value=["first", "second"]),
                    patch("contributors.issue_contributors", return_value=["issue-author"]),
                    patch("contributors.avatar_data_uri", return_value="data:image/png;base64,"),
                    patch.object(contributors, "MAX", 1),
                ):
                    contributors.main()
            finally:
                os.chdir(previous_directory)

            with open(os.path.join(directory, "README.md"), encoding="utf-8") as file:
                readme = file.read()

        self.assertIn('href="https://github.com/issue-author"', readme)
        self.assertNotIn('href="https://github.com/second"', readme)


if __name__ == "__main__":
    unittest.main()
