import unittest


class EntryPointTests(unittest.TestCase):
    def test_import_does_not_run_commands(self):
        import mathtool                    # не должен читать ввод и завершаться
        self.assertIn("select", mathtool.HANDLERS)
        self.assertIn("shuffle", mathtool.HANDLERS)

    def test_main_guard_present(self):
        with open("mathtool.py", encoding="utf-8") as f:
            self.assertIn('if __name__ == "__main__"', f.read())


if __name__ == "__main__":
    unittest.main()