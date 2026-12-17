"""Progress reporting for a local-model download."""
import importlib.machinery
import importlib.util
from pathlib import Path
import unittest


loader = importlib.machinery.SourceFileLoader("lili", str(Path(__file__).resolve().parents[1] / "bin/lili-crash"))
spec = importlib.util.spec_from_loader(loader.name, loader)
lili = importlib.util.module_from_spec(spec)
loader.exec_module(lili)


class PullSpeedTests(unittest.TestCase):
    def test_speed_averages_the_last_three_seconds(self):
        samples = []
        self.assertIsNone(lili.pull_speed(samples, 0, 10.0))
        self.assertEqual(lili.pull_speed(samples, 2_000_000, 11.0), 2_000_000)
        self.assertEqual(lili.pull_speed(samples, 3_000_000, 12.0), 1_500_000)
        # The sample at 10s is now 4s old; the average starts at 11s, three seconds back.
        self.assertEqual(lili.pull_speed(samples, 9_000_000, 14.0), 2_333_333.3333333335)

    def test_speed_is_human_readable(self):
        self.assertEqual(lili.speed_text(3_000), "3.0 kB/s")
        self.assertEqual(lili.speed_text(14_000_000), "14.0 MB/s")


if __name__ == "__main__":
    unittest.main()
