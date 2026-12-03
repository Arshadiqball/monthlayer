import tempfile, unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fossilprompt

class FossilPromptTests(unittest.TestCase):
    def test_checkout_restores_older_layer(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fossilprompt.init_layers(root)
            first = fossilprompt._git(root, "rev-parse", "HEAD").strip()
            fossilprompt.commit_layer(root, "second layer\n", "second")
            restored = fossilprompt.checkout_layer(root, first)
            self.assertEqual(restored, "initial\n")
            self.assertEqual((root / "PROMPT.md").read_text(encoding="utf-8"), "initial\n")

    def test_fixture_sees_checked_out_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fossilprompt.init_layers(root)
            fossilprompt.commit_layer(root, "be brief\n", "brief")
            text = (root / "PROMPT.md").read_text(encoding="utf-8")
            self.assertEqual(fossilprompt.run_fixture(text, lambda prompt: prompt.strip()), "be brief")

    def test_unchanged_layer_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fossilprompt.init_layers(root)
            with self.assertRaises(ValueError):
                fossilprompt.commit_layer(root, "initial\n", "again")

    def test_blank_message_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            fossilprompt.init_layers(root)
            with self.assertRaises(ValueError):
                fossilprompt.commit_layer(root, "changed\n", " ")

if __name__ == "__main__":
    unittest.main()
