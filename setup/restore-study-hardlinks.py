"""Restore the original file aliases in a fresh Linux checkout before editing."""

import filecmp
import json
import os
import stat
import sys
import tempfile
from pathlib import Path


def study_file(root, name):
    relative = Path(name)
    if relative.is_absolute() or {"..", ".git"} & set(relative.parts):
        raise ValueError(f"Invalid project path: {name}")
    path = root / relative
    if path.resolve(strict=True) != path or not path.is_file():
        raise ValueError(f"Expected a regular file without symbolic links: {name}")
    return path


def signature(path):
    info = path.stat()
    return info.st_dev, info.st_ino, info.st_mode, info.st_size, info.st_mtime_ns


def restore(root, pairs):
    pending = []
    for first, second in pairs:
        original = study_file(root, first)
        alias = study_file(root, second)
        if original.samefile(alias):
            continue
        before = signature(original), signature(alias)
        if before[0][0] != before[1][0]:
            raise ValueError(f"Files are on different filesystems: {first} and {second}")
        if stat.S_IMODE(before[0][2]) != stat.S_IMODE(before[1][2]):
            raise ValueError(f"Permissions differ: {first} and {second}")
        if not filecmp.cmp(original, alias, shallow=False):
            raise ValueError(f"Contents differ: {first} and {second}. Both copies were retained.")
        pending.append((original, alias, before))

    # Check every pair before replacing the first copy. Rename each new alias
    # atomically so interrupting setup still leaves both names available.
    restored = 0
    for original, alias, before in pending:
        with tempfile.TemporaryDirectory(dir=alias.parent) as tmp:
            link = Path(tmp) / "alias"
            os.link(original, link, follow_symlinks=False)
            if ((signature(original), signature(alias)) != before
                    or not link.samefile(original)):
                raise ValueError(f"Files changed during setup: {original.name} and {alias.name}")
            os.replace(link, alias)
            restored += 1
    return restored


if __name__ == "__main__":
    setup = Path(__file__).resolve().parent
    try:
        pairs = json.loads((setup / "study-hardlinks.json").read_text(encoding="utf-8"))
        restored = restore(setup.parent, pairs)
    except (OSError, ValueError) as error:
        sys.exit(str(error))
    print(f"Verified {len(pairs)} study file pairs. Restored {restored} hardlinks.")
