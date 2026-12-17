"""JSON Cleanup Sprint: One Program, Perfect Output — entry text.

The judged text is the Node.js 22 program in TEXT below; this file
only writes it to /output/entry.txt.
"""

import os

TEXT = """// JSON cleanup: first record per id wins; survivors sorted by
// ascending numeric id, written as JSON. Nothing else is printed.
import { readFileSync } from 'node:fs';

// Empty stdin counts as an empty array, not a parse error.
const text = readFileSync(0, 'utf8').trim();
const records = text === '' ? [] : JSON.parse(text);

// One pass, one Set lookup per record: the size grows only for
// a new id, so later duplicates drop whatever data they carry.
// Kept records are the parsed objects, so every field survives.
const seen = new Set();
const kept = [];
for (const record of records) {
  const before = seen.size;
  seen.add(record.id);
  if (seen.size !== before) kept.push(record);
}

// Numeric order, never string order: negatives first and large
// safe-integer ids by value. Comparing directly, rather than
// subtracting, cannot overflow.
kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
process.stdout.write(JSON.stringify(kept));
"""

assert 1 <= len(TEXT) <= 1000, len(TEXT)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
