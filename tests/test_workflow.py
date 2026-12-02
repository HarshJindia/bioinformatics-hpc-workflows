import tempfile
import unittest
from pathlib import Path
from batch_summary import read_manifest, run


class ManifestTests(unittest.TestCase):
    def test_array_task_is_independent(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(run('examples/manifest.csv', directory, index=1), 1)
            self.assertEqual([p.name for p in Path(directory).iterdir()], ['sample_B.json'])
            with self.assertRaises(FileExistsError):
                run('examples/manifest.csv', directory, index=1)

    def test_bad_identifier_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / 'manifest.csv'
            p.write_text('sample_id,input_csv\n../bad,source.csv\n')
            with self.assertRaises(ValueError):
                read_manifest(p)

    def test_outside_index_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(IndexError):
                run('examples/manifest.csv', directory, index=3)


if __name__ == '__main__':
    unittest.main()
