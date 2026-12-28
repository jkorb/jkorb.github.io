#!/usr/bin/env python3
"""Install the four PDFs built by jkorb/cv into a Hugo build."""

import argparse
import json
from pathlib import Path
import tempfile


def install_cvs(source, destination):
    manifest = Path(__file__).resolve().parents[1] / 'data/cv.json'
    cvs = json.loads(manifest.read_text())
    destination.mkdir(parents=True, exist_ok=True)
    # Validate the entire set before replacing any existing public file.
    with tempfile.TemporaryDirectory(prefix='.cvs-', dir=destination) as staging:
        for language, cv in cvs.items():
            pdf = source / cv['source']
            if pdf.is_symlink() or not pdf.is_file():
                raise ValueError(f'Expected a regular PDF file at {pdf}')
            data = pdf.read_bytes()
            if not data.startswith(b'%PDF-') or b'%%EOF' not in data[-1024:]:
                raise ValueError(f'Invalid or incomplete PDF: {pdf}')
            (Path(staging) / f'{language}.pdf').write_bytes(data)

        for language, cv in cvs.items():
            output = destination / cv['path']
            output.parent.mkdir(parents=True, exist_ok=True)
            (Path(staging) / f'{language}.pdf').replace(output)
            print(f"Installed {cv['source']} at {output}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='Directory containing the compiled CVs')
    parser.add_argument('destination', nargs='?', type=Path, default=Path('public'))
    args = parser.parse_args()
    install_cvs(args.source, args.destination)
