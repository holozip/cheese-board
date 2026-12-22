import json
import unittest
from unittest.mock import Mock

from milestones import progress, public_counts


class MilestoneTests(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(progress(1, (2, 16)), "1 / 2  (1 to go)")
        self.assertEqual(progress(2, (2, 16)), "2 / 16  (14 to go)")
        self.assertEqual(progress(16, (2, 16)), "16  (highest estimate reached)")

    def test_public_counts(self):
        for repos, stars in [([], 0), ([{"stargazerCount": 5}], 5)]:
            with self.subTest(repos=repos):
                api = Mock(return_value=json.dumps({"data": {
                    "viewer": {"repositories": {"nodes": repos}},
                    "search": {"issueCount": 6},
                }}))
                self.assertEqual(public_counts(api, "octocat"), (6, stars))
                self.assertIn("is:public author:octocat", api.call_args.args[-1])
