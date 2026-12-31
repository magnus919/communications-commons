"""Build and verify the exact ZIP distributed to skill users."""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = 'communications-commons'


def files():
    tracked = subprocess.check_output(
        ['git', 'ls-files', '-z', '--', 'SKILL.md', 'LICENSE.md',
         'agents', 'assets', 'references', 'scripts'], cwd=ROOT
    ).decode().rstrip('\0').split('\0')
    result = {}
    for name in tracked:
        path = ROOT / name
        if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(ROOT):
            raise ValueError(f'Unexpected file: {name}')
        result[f'{NAME}/{name}'] = path.read_bytes()
    return result


def build(dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(dest, 'w') as archive:
        for name, data in sorted(files().items()):
            info = ZipInfo(name)  # fixed date, stable ordering
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)


def verify(dest):
    expected = files()
    with tempfile.TemporaryDirectory() as tmp:
        skill = Path(tmp) / NAME
        with ZipFile(dest) as archive:
            names = archive.namelist()
            if sorted(names) != sorted(expected):
                raise ValueError('ZIP has missing, duplicate, renamed or unexpected files')
            for name in names:
                if archive.read(name) != expected[name]:
                    raise ValueError(f'Content mismatch: {name}')
            archive.extractall(tmp)
        subprocess.run(['agentskills', 'validate', str(skill)], check=True)
        # Run the repository suite against only the extracted implementation.
        shutil.copytree(ROOT / 'tests', skill / 'tests', ignore=shutil.ignore_patterns('__pycache__'))
        subprocess.run([sys.executable, '-B', '-m', 'unittest', 'discover', '-s', 'tests'],
                       cwd=skill, check=True)
    print(f'Validated {len(expected)} packaged files')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', type=Path, help='validate an existing ZIP without rebuilding')
    args = parser.parse_args()
    path = args.check or ROOT / 'dist' / f'{NAME}.zip'
    if not args.check:
        build(path)
    verify(path)
    if not args.check:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        path.with_suffix('.zip.sha256').write_text(f'{digest}  {path.name}\n', encoding='ascii')
