"""Validate the public print bundle using only Python's standard library."""

from collections import defaultdict
from pathlib import Path
import math
import struct
import unittest
from xml.etree import ElementTree
from zipfile import ZipFile

ASSETS = Path(__file__).resolve().parents[1] / "assets/models/z6"


class JetpackTest(unittest.TestCase):
    def test_studio_and_previews(self):
        scene = (ASSETS / "Z6-Pair.blend").read_bytes()
        self.assertTrue(scene.startswith(b"BLENDER"))
        for marker in (b"Olive-Light-Wear", b"Ochre-Worn", b"Enamel wear"):
            self.assertIn(marker, scene)
        for name in ("Z6-Pair.png", "Z6-Print-Comparison.png"):
            preview = (ASSETS / name).read_bytes()
            self.assertTrue(preview.startswith(b"\x89PNG\r\n\x1a\n"))
            self.assertNotIn(b"tEXtFile", preview)
        for marker in (b"/Users/", b"/home/", b"Jetpack.STL", b"USW-source.png"):
            self.assertNotIn(marker, scene)

    def test_print_models(self):
        for stem in ("Z6-Easy", "Z6-Print"):
            with self.subTest(model=stem):
                self.check_mesh(stem)

    def test_split_meshes(self):
        for stem, length in {
            "Z6-Body": 63.50, "Z6-Left": 82.70, "Z6-Right": 82.70,
            "Z6-Top": 12.452, "Z6-Pin": 4.0, "Gauge-Left": 82.70,
            "Gauge-Right": 82.70, "Test-Left": 8.687, "Test-Right": 8.687,
            "Test-Clip": 22.70, "Test-Stud": 19.00,
        }.items():
            with self.subTest(model=stem):
                self.check_mesh("split-v2/" + stem, length)

    def test_split_handoff(self):
        folder = ASSETS / "split-v2"
        scene = (folder / "Z6-Studio-Ready.blend").read_bytes()
        self.assertTrue(scene.startswith(b"BLENDER"))
        for marker in (b"01-Mounts", b"02-Collar", b"03-Assembly", b"04-Exterior"):
            self.assertTrue(marker in scene, marker)
        for marker in (b"/Users/", b"/home/", b"Jetpack.STL", b"USW-source.png"):
            self.assertFalse(marker in scene, marker)
        renders = folder / "renders"
        for path in (folder / "Assembly.png", renders / "Z6-Olive-OpenAI.png",
                     renders / "Z6-Olive-Studio.png", *renders.glob("[0-9][0-9]-*-Studio.png")):
            self.assertTrue(path.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
            self.assertFalse(b"tEXtFile" in path.read_bytes())
        for name, source, count in (("Z6-Fit-V2", folder, 13),
                                    ("Z6-Split-V2", folder, 24),
                                    ("Z6-Studio-Views", renders, 4)):
            with ZipFile(folder / (name + ".zip")) as archive:
                self.assertEqual(len(set(archive.namelist())), count)
                for item in archive.namelist():
                    self.assertEqual(Path(item).name, item)
                    self.assertTrue(archive.read(item) == (source / item).read_bytes(), item)

    def check_mesh(self, stem, length=120):
        data = (ASSETS / (stem + ".stl")).read_bytes()
        count = struct.unpack_from("<I", data, 80)[0]
        self.assertEqual(len(data), 84 + 50 * count)
        self.assertGreater(count, 0)
        edges = set()
        neighbors = defaultdict(set)
        for row in struct.iter_unpack("<12fH", data[84:]):
            a, b, c = row[3:6], row[6:9], row[9:12]
            self.assertEqual(len({a, b, c}), 3)
            for start, end in ((a, b), (b, c), (c, a)):
                self.assertNotIn((start, end), edges)
                edges.add((start, end))
                neighbors[start].add(end)
        self.assertTrue(all((v, u) in edges for u, v in edges))
        seen = set()
        stack = [next(iter(neighbors))]
        while stack:
            point = stack.pop()
            if point not in seen:
                seen.add(point)
                stack.extend(neighbors[point] - seen)
        self.assertEqual(len(seen), len(neighbors))
        self.assertTrue(all(math.isfinite(x) for v in seen for x in v))
        self.assertAlmostEqual(min(p[2] for p in seen), 0, places=4)
        self.assertAlmostEqual(max(p[1] for p in seen) - min(p[1] for p in seen), length, places=3)

        with ZipFile(ASSETS / (stem + ".3mf")) as archive:
            root = ElementTree.fromstring(archive.read("3D/3dmodel.model"))
        self.assertEqual(root.get("unit"), "millimeter")
        self.assertEqual(len(root.findall("./{*}build/{*}item")), 1)
        points = [tuple(float(v.get(axis)) for axis in "xyz")
                  for v in root.iterfind(".//{*}vertex")]
        triangles = root.findall(".//{*}triangle")
        self.assertEqual(len(triangles), count)
        for row, tri in zip(struct.iter_unpack("<12fH", data[84:]), triangles):
            for i, key in enumerate(("v1", "v2", "v3")):
                self.assertLess(math.dist(points[int(tri.get(key))], row[3+i*3:6+i*3]), 0.0001)
