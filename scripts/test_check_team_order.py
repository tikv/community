import json
import tempfile
import unittest
from pathlib import Path

from check_team_order import check


class TeamOrderTest(unittest.TestCase):
    def check_data(self, data):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "team.json"
            path.write_text(json.dumps(data))
            return check(path)

    def test_sorted_member_list_passes(self):
        self.assertEqual([], self.check_data({"maintainers": ["alice", "Bob"]}))

    def test_out_of_order_member_list_is_reported(self):
        errors = self.check_data({"maintainers": ["Bob", "alice"]})
        self.assertEqual(1, len(errors))
        self.assertIn("maintainers is not sorted", errors[0])

    def test_comment_is_not_checked(self):
        self.assertEqual([], self.check_data({"_comment": ["z", "a"], "reviewers": []}))


if __name__ == "__main__":
    unittest.main()
