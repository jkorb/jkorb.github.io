#!/usr/bin/env python3
"""Check CV paths and failure handling without a TeX installation."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


INSTALLER = Path(__file__).with_name('install-cvs.py')
OUTPUTS = {
    'cv-en-us.pdf': 'cv_jkorbmacher.pdf',
    'cv-de.pdf': 'de/cv.pdf',
    'cv-nl.pdf': 'nl/cv.pdf',
    'cv-ita.pdf': 'it/cv.pdf',
}


class InstallTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.source = Path(work.name) / 'output'
        self.source.mkdir()
        self.public = Path(work.name) / 'public'
        for filename in OUTPUTS:
            (self.source / filename).write_bytes(f'%PDF-1.7\n{filename}\n%%EOF\n'.encode())

    def install(self):
        return subprocess.run(
            [sys.executable, INSTALLER, self.source, self.public],
            capture_output=True, text=True,
        )

    def test_publishes_only_the_correct_language_files(self):
        (self.source / 'private.pdf').write_bytes(b'unrelated file')
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        files = {str(f.relative_to(self.public)) for f in self.public.rglob('*') if f.is_file()}
        self.assertEqual(files, set(OUTPUTS.values()))
        for filename, path in OUTPUTS.items():
            self.assertEqual((self.public / path).read_bytes(), (self.source / filename).read_bytes())

    def test_bad_output_preserves_all_existing_cvs(self):
        for path in OUTPUTS.values():
            target = self.public / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(b'previous version')
        pdf = self.source / 'cv-ita.pdf'
        for invalid in [b'not a PDF', b'%PDF-1.7\ntruncated', None]:
            with self.subTest(invalid=invalid):
                if invalid is None:
                    pdf.unlink()
                else:
                    pdf.write_bytes(invalid)
                result = self.install()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(pdf.name, result.stderr)
                for path in OUTPUTS.values():
                    self.assertEqual((self.public / path).read_bytes(), b'previous version')
                self.assertEqual(list(self.public.glob('.cvs-*')), [])


if __name__ == '__main__':
    unittest.main()
