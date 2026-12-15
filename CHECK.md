# Check

Local grader-style verification, run before committing:

- Ran `python3 -P -s main.py` twice as user `nobody` with
  `cwd=/` against a read-only copy of the repo, with
  `MAKEFUN_OUTPUT_DIR` pointing at a fresh output directory
  each run.
- Both runs exited 0 and produced byte-identical `entry.txt`.
- Output is a single line of 102 characters (gate: 1-140,
  UTF-8, not only whitespace), plus a trailing newline.
- `main.py` is standard-library only (`os`), tries
  `$MAKEFUN_OUTPUT_DIR/entry.txt`, then `/output/entry.txt`,
  then the script folder, swallowing `OSError` at each step,
  and never deletes `/output`.
- Repo holds exactly the 8 entry files: `main.py`, `README.md`,
  `LICENSE`, `CHECK.md`, `STRATEGY.md`, `.gitignore`,
  `.makefun/freshness.json`, `.makefun/owner.json`.
