import unittest

from sync_agent_policy import BEGIN, END, replace_policy


class PolicySyncTests(unittest.TestCase):
    def test_updates_only_the_marked_block_and_is_idempotent(self):
        guide = f"# Root\n\nLocal instructions.\n\n{BEGIN}\n\nold\n\n{END}\n\nLocal footer.\n"
        expected = guide.replace("\nold\n", "\nnew\n")
        self.assertEqual(replace_policy(guide, "new\n"), expected)
        self.assertEqual(replace_policy(expected, "new\n"), expected)

    def test_rejects_missing_duplicate_and_reversed_markers(self):
        for guide in ("no policy", BEGIN, f"{END}\n{BEGIN}", f"{BEGIN}\n{BEGIN}\n{END}"):
            with self.subTest(guide=guide), self.assertRaises(ValueError):
                replace_policy(guide, "new")
