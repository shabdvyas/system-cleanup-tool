#!/usr/bin/env python3
"""System Cleanup Tool - find junk files (temp files, caches, old logs) and free space.

Dry-run by default: it only lists what it found. Use --delete to actually
remove files (you will be asked to confirm first).

Usage:
    python3 system_cleanup_tool.py
    python3 system_cleanup_tool.py --dirs /tmp ~/Downloads --delete
"""
import argparse
import os
import sys
import tempfile

JUNK_SUFFIXES = {".tmp", ".temp", ".log", ".bak", ".cache", ".swp"}
JUNK_DIRS = {"__pycache__", ".cache", "node_modules/.cache"}


def find_junk(directories):
    found = []
    for base in directories:
        if not os.path.isdir(base):
            print(f"Skipping missing folder: {base}")
            continue
        for root, dirs, files in os.walk(base):
            for name in files:
                if os.path.splitext(name)[1].lower() in JUNK_SUFFIXES:
                    path = os.path.join(root, name)
                    try:
                        found.append((path, os.path.getsize(path)))
                    except OSError:
                        pass
            for dirname in list(dirs):
                if dirname in JUNK_DIRS:
                    path = os.path.join(root, dirname)
                    total = sum(
                        os.path.getsize(os.path.join(r, f))
                        for r, _, fs in os.walk(path) for f in fs
                        if os.path.isfile(os.path.join(r, f))
                    )
                    found.append((path + " (folder)", total))
    return found


def human(size):
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def main():
    parser = argparse.ArgumentParser(description="Find junk files and free up disk space.")
    parser.add_argument("--dirs", nargs="*", default=[tempfile.gettempdir()],
                        help="Folders to scan (default: system temp folder)")
    parser.add_argument("--delete", action="store_true", help="Actually delete the junk files")
    parser.add_argument("--yes", action="store_true", help="Skip the confirmation prompt")
    args = parser.parse_args()

    junk = find_junk(args.dirs)
    total = sum(size for _, size in junk)
    print(f"Found {len(junk)} junk item(s), total {human(total)}:")
    for path, size in sorted(junk, key=lambda item: -item[1])[:50]:
        print(f"  {human(size):>10}  {path}")
    if len(junk) > 50:
        print(f"  ... and {len(junk) - 50} more")

    if not args.delete or not junk:
        print("\nDry run only — nothing deleted. Re-run with --delete to clean up.")
        return 0
    if not args.yes:
        answer = input(f"\nDelete {len(junk)} item(s) ({human(total)})? Type YES to confirm: ")
        if answer.strip() != "YES":
            print("Cancelled — nothing deleted.")
            return 0
    deleted, freed = 0, 0
    for path, size in junk:
        target = path[:-len(" (folder)")] if path.endswith(" (folder)") else path
        try:
            if os.path.isdir(target):
                import shutil
                shutil.rmtree(target)
            else:
                os.remove(target)
            deleted += 1
            freed += size
        except OSError as exc:
            print(f"Could not delete {target}: {exc}")
    print(f"Deleted {deleted} item(s), freed {human(freed)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
