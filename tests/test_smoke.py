from __future__ import annotations

import unittest


class TestSmoke(unittest.TestCase):
    def test_import_console(self) -> None:
        # Ensure the console utilities module is importable
        import app.utils.console  # noqa: F401

    def test_ok_fail_is_string_and_differs(self) -> None:
        from app.utils.console import ok_fail

        self.assertIsInstance(ok_fail(True), str)
        self.assertIsInstance(ok_fail(False), str)
        self.assertNotEqual(ok_fail(True), ok_fail(False))


if __name__ == "__main__":
    unittest.main()
