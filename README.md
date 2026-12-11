# System Cleanup Tool

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Automation](https://img.shields.io/badge/Type-Automation-orange)

Find junk files — temp files, old logs, backups, and cache folders — and free up disk space safely.

## Features

- Scans for `.tmp`, `.log`, `.bak`, `.cache`, and other junk files
- Finds junk folders such as `__pycache__` and `.cache`
- Shows each item's size and the total reclaimable space
- Dry-run by default: nothing is deleted unless you pass `--delete`
- Deletion asks for a typed `YES` confirmation first

## How to Run

```bash
python3 system_cleanup_tool.py
python3 system_cleanup_tool.py --dirs /tmp ~/Downloads --delete
```

## Example output

```
Found 4 junk item(s), total 12.5 MB:
      8.2 MB  /tmp/build.log
      3.1 MB  /tmp/session.tmp
Dry run only — nothing deleted. Re-run with --delete to clean up.
```

## Author

Shabd Vyas
