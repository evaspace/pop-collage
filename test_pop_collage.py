import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "scripts"))

import cutout
import numpy as np
from PIL import Image


class PopCollage(unittest.TestCase):
    def test_decor_files_used_by_the_css(self):
        items = ["dots:mag:#E92A76", "dots:main:#A892DA", "rays:main:#A892DA", "rays:sun:#F3921B", "burst:mag:#E92A76"]
        with tempfile.TemporaryDirectory() as out:
            subprocess.run([sys.executable, str(HERE / "scripts/decor.py"), out, *items], check=True)
            css = (HERE / "assets/pop.css").read_text()
            for item in items:
                shape, name, color = item.split(":")
                file = f"{shape}-{name}.svg"
                self.assertIn(file, css)
                self.assertIn(color, (Path(out) / file).read_text())
                ElementTree.parse(Path(out) / file)

    def test_halftone_keeps_the_brightness_order(self):
        means = [np.asarray(cutout.screen(Image.new("L", (120, 120), v), 7)).mean() for v in (40, 128, 220)]
        self.assertEqual(means, sorted(means))
        self.assertGreater(means[2] - means[0], 100)


if __name__ == "__main__":
    unittest.main()
