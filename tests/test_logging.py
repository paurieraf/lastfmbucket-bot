import logging
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import bot  # noqa: E402, F401


class TestLogging(unittest.TestCase):
    def test_httpx_request_urls_are_not_logged(self):
        """Telegram request URLs contain the bot token."""
        self.assertFalse(logging.getLogger("httpx").isEnabledFor(logging.INFO))


if __name__ == "__main__":
    unittest.main()
