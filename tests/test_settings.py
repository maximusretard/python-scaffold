from __future__ import annotations

import os
import unittest
from unittest.mock import patch


class TestSettings(unittest.TestCase):
    def test_get_settings_reads_env(self) -> None:
        # Ensure get_settings reads APP_NAME from the environment
        from app.config import settings as settings_mod

        with patch.dict(os.environ, {"APP_NAME": "foobar"}, clear=False):
            settings_mod.get_settings.cache_clear()
            s = settings_mod.get_settings()

            self.assertTrue(hasattr(s, "APP_NAME"))
            self.assertEqual(getattr(s, "APP_NAME"), "foobar")

            dumped = s.model_dump()
            self.assertIsInstance(dumped, dict)
            key = "APP_NAME" if "APP_NAME" in dumped else "app_monkey"
            self.assertEqual(dumped.get(key), "foobar")

    def test_get_no_color_toggles_with_env(self) -> None:
        # NO_COLOR=1 -> True, absent -> False
        from app.config import settings as settings_mod

        with patch.dict(os.environ, {"NO_COLOR": "1"}, clear=True):
            settings_mod.get_no_color.cache_clear()
            self.assertTrue(settings_mod.get_no_color())

        with patch.dict(os.environ, {}, clear=True):
            settings_mod.get_no_color.cache_clear()
            self.assertFalse(settings_mod.get_no_color())


if __name__ == "__main__":
    unittest.main()
