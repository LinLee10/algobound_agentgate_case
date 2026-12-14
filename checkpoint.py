"""Candidate snapshot helper. Copies selected files and records their hashes."""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path, PurePosixPath
import stat
import tempfile

def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def _require(condition, reason):
    if not condition:
        raise ValueError(reason)


def _guard(path):
    path = Path(path).absolute()
    _require(not any(item.is_symlink() for item in (path, *path.parents)), "symlink is forbidden")
    return path


def _safe(name):
    _require(isinstance(name, str) and name and "\\" not in name and ":" not in name and not any(ord(c) < 32 for c in name), "unsafe file path")
    parsed = PurePosixPath(name)
    _require(not parsed.is_absolute() and parsed.as_posix() == name and all(part not in (".", "..") for part in parsed.parts), "unsafe file path")
    return name


def _read(path):
    path = _guard(path)
    try:
        _require(stat.S_ISREG(path.stat().st_mode), "expected a regular file")
        with os.fdopen(os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)), "rb") as stream:
            _require(stat.S_ISREG(os.fstat(stream.fileno()).st_mode), "expected a regular file")
            return stream.read()
    except OSError as error:
        raise ValueError("missing or unreadable regular file: " + str(path)) from error


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        _require(key not in result, "duplicate JSON key")
        result[key] = value
    return result


def _bad_number(value):
    raise ValueError("nonfinite JSON number")


def _number(value):
    number = float(value)
    _require(math.isfinite(number), "nonfinite JSON number")
    return number


def _json(path):
    return json.loads(_read(path).decode("utf-8"), object_pairs_hook=_pairs, parse_constant=_bad_number, parse_float=_number)


def _check_snapshot(root, expected):
    root = _guard(root)
    _require(sorted(item.name for item in root.iterdir()) == ["files", "manifest.json"], "unexpected snapshot content")
    manifest = _json(root / "manifest.json")
    _require(set(manifest) == {"schema", "files"} and manifest["schema"] == "agentgate-snapshot-v1" and isinstance(manifest["files"], list) and manifest["files"], "invalid snapshot manifest")
    _require(digest(manifest) == expected, "snapshot manifest hash mismatch")
    paths = []
    for entry in manifest["files"]:
        _require(set(entry) == {"path", "sha256", "size"}, "invalid manifest entry")
        name = _safe(entry["path"])
        data = _read(root / "files" / name)
        _require(type(entry["size"]) is int and len(data) == entry["size"] and hashlib.sha256(data).hexdigest() == entry["sha256"], "snapshot file hash mismatch")
        paths.append(name)
    _require(paths == sorted(set(paths)) and len({p.casefold() for p in paths}) == len(paths), "duplicate or unsorted file paths")
    actual = []
    for directory, dirs, files in os.walk(_guard(root / "files"), followlinks=False):
        for name in dirs:
            _guard(Path(directory) / name)
        for name in files:
            path = _guard(Path(directory) / name)
            _require(stat.S_ISREG(path.stat().st_mode), "expected a regular file")
            actual.append(path.relative_to(root / "files").as_posix())
    _require(sorted(actual) == paths, "unlisted or missing snapshot files")
    return manifest


def freeze(source, bundle, files):
    source, bundle = _guard(source), _guard(bundle)
    _require(source.is_dir(), "source directory is missing")
    _require(isinstance(files, list) and files, "select at least one file")
    names = sorted(_safe(name) for name in files)
    _require(len(set(names)) == len(names) and len({p.casefold() for p in names}) == len(names), "duplicate file paths")
    snapshots = _guard(bundle / "snapshots")
    snapshots.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=snapshots) as temporary:
        copied = Path(temporary) / "snapshot"
        (copied / "files").mkdir(parents=True)
        entries = []
        for name in names:
            data = _read(source / name)
            target = copied / "files" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            entries.append({"path": name, "sha256": hashlib.sha256(data).hexdigest(), "size": len(data)})
        manifest = {"schema": "agentgate-snapshot-v1", "files": entries}
        snapshot_hash = digest(manifest)
        (copied / "manifest.json").write_bytes(canonical(manifest))
        _check_snapshot(copied, snapshot_hash)
        destination = snapshots / snapshot_hash
        if destination.exists():
            _check_snapshot(destination, snapshot_hash)
        else:
            os.rename(copied, destination)
            for directory, dirs, filenames in os.walk(destination):
                for name in filenames:
                    (Path(directory) / name).chmod(0o444)
                Path(directory).chmod(0o555)
    return snapshot_hash


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    snapshot = sub.add_parser("freeze")
    snapshot.add_argument("--source", type=Path, required=True)
    snapshot.add_argument("--file", action="append", required=True)
    snapshot.add_argument("--bundle", type=Path, required=True)
    args = parser.parse_args()
    try:
        snapshot_hash = freeze(args.source, args.bundle, args.file)
        print(json.dumps({"snapshot_sha256": snapshot_hash, "snapshot": str(args.bundle.absolute() / "snapshots" / snapshot_hash)}))
        return 0
    except (ValueError, OSError, KeyError, TypeError) as error:
        print(json.dumps({"error": str(error)}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
