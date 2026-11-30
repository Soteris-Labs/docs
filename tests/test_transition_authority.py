"""Keep published transition roles consistent with backend-only state commits."""

from pathlib import Path
import unittest


WORKFLOW = Path(__file__).resolve().parents[1] / "site/workflow"


class TransitionAuthorityTest(unittest.TestCase):
    def test_forward_path_separates_source_from_committer(self):
        page = (WORKFLOW / "state-transitions.mdx").read_text()
        self.assertIn("| From | To | Trigger | Actor / input source |", page)
        self.assertIn(
            "The actor / input source names who provides input, requests the transition, or approves it.",
            page,
        )
        self.assertIn("Only the Soteris backend commits state changes.", page)
        self.assertNotIn("authority allowed to make it", page)
        self.assertNotIn("authority names who is allowed to commit it", page)

    def test_exception_paths_separate_source_from_committer(self):
        page = (WORKFLOW / "exception-paths.mdx").read_text()
        self.assertIn("| From | To | Trigger | Actor / input source | Status |", page)
        self.assertIn(
            "The actor / input source names who provides input, requests the transition, or approves it.",
            page,
        )
        self.assertIn("Only the Soteris backend commits state changes.", page)

    def test_actor_boundaries_assign_commits_to_backend(self):
        page = (WORKFLOW / "actor-boundaries.mdx").read_text()
        self.assertIn("only the backend commits state", page)
        self.assertIn("State changes when the Soteris backend commits the transition", page)
        self.assertNotIn("actor with authority for that transition commits it", page)


if __name__ == "__main__":
    unittest.main()
